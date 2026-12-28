"""US8130451B2/embodiment-1: zoom lens, 14 elements, 1.96 to 114.22 mm, f/1.86 to 5.04. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20, d25
    1: (1.96, 1.86, 30.44, 0.8, 22.51, 0.7, 6.2, 7.61),
    2: (8.89, 3.48, 7.37, 13.82, 9.49, 0.7, 3.63, 10.18),
    3: (22.96, 4.02, 2.87, 18.16, 5.15, 0.7, 2.23, 11.58),
    4: (70.48, 4.5, 0.93, 21.97, 1.34, 0.7, 8.1, 5.71),
    5: (87.89, 4.7, 0.75, 21.97, 1.34, 3.7, 6.69, 4.07),
    6: (114.22, 5.04, 0.58, 21.97, 1.34, 6.7, 6.3, 1.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-4.64973, -2.06221e-04, -3.08941e-06, 1.06856e-07, 4.86653e-24),
}  # fmt: skip


def rows(d7, d14, d17, d20, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.115, 1.6, (1.80518, 25.4)),  # 1
        (28.183, 5.51, (1.48749, 70.2)),
        (-319.832, 0.15, None),
        (28.377, 3.59, (1.618, 63.3)),
        (235.037, 0.15, None),  # 5
        (25.819, 1.94, (1.6516, 58.5)),
        (42.915, d7, None),
        (33.928, 0.6, (1.883, 40.8)),
        (6.347, 2.3, None),
        (-10.901, 0.5, (1.816, 46.6)),  # 10
        (7.451, 0.55, None),
        (8.613, 2.1, (1.84666, 23.9)),
        (-20.048, 0.5, (1.7725, 49.6)),
        (25.633, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (14.709, 1.76, (1.48749, 70.2)),
        (-10.65, d17, None),
        (-8.077, 0.5, (1.883, 40.8)),
        (21.609, 1.42, (1.84666, 23.9)),
        (-22.197, d20, None),  # 20
        (14.876, 1.7, (1.58313, 59.4)),
        (-17.012, 0.15, None),
        (-45.154, 0.5, (1.92286, 18.9)),
        (17.344, 1.86, (1.804, 46.6)),
        (-13.466, d25, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 2.86, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
