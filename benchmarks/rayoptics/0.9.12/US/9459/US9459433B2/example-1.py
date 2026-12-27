"""US9459433B2/example-1: zoom lens, 17 elements, 40.81 to 147 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d24, d26
    1: (40.81, 2.88, 15.145, 2.37405, 53.60336, 2.66, 17.40204, 2.75105),
    2: (77.27, 2.88, None, 30.19289, 25.78456, 4.51221, 14.96669, 3.33413),
    3: (147.0, 2.88, None, 54.03064, 1.94673, 3.35411, 16.40901, 3.05003),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -2.0856e-06, 7.5646e-09, 8.5023e-11, -3.0217e-13),
    15: (0.0, 1.4855e-05, 9.4303e-09, 1.045e-10, -3.4344e-13),
    24: (-0.6116, 3.8316e-06, 9.5787e-09, -2.1039e-11, 0.0),
    27: (-0.0172, -3.6348e-06, -4.7277e-09, 1.3666e-12, 0.0),
}  # fmt: skip


def rows(d5, d12, d21, d24, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.3375, 2.6, (1.7552, 27.51)),  # 1
        (82.5673, 7.84, (1.497, 81.61)),
        (-416.6091, 0.15, None),
        (90.726, 5.49, (1.43875, 94.93)),
        (505.9141, d5, None),  # 5
        (-508.8493, 3.09, (1.84666, 23.78)),
        (-91.3157, 0.15, None),
        (-494.7262, 1.6, (1.497, 81.61)),
        (30.3801, 2.57, (1.84666, 23.78)),
        (34.4288, 5.76, None),  # 10
        (-37.0156, 1.5, (1.804, 46.57)),
        (-1277.2503, d12, None),
        (0.0, 1.7, None),  # 13: stop
        (37.4087, 5.49, (1.497, 81.61)),
        (-95.1515, 5.79, None),  # 15
        (62.6888, 1.5, (1.76182, 26.52)),
        (33.5342, 7.08, (1.497, 81.61)),
        (-35.3755, 0.15, None),
        (170.5876, 3.08, (1.59282, 68.63)),
        (-69.197, 1.3, (1.64769, 33.79)),  # 20
        (-143.004, d21, None),
        (0.0, 1.74, (1.92286, 18.9)),
        (-79.8304, 1.0, (1.7432, 49.29)),
        (20.8, d24, None),
        (-220.9532, 1.2, (1.5927, 35.31)),  # 25
        (31.1472, d26, None),
        (31.3625, 9.59, (1.8061, 40.88)),
        (-24.0, 1.5, (1.64769, 33.79)),
        (0.0, 22.8, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
