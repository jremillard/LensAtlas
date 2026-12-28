"""US8169711B2/embodiment-2: zoom lens, 11 elements, 4.4 to 68.24 mm, f/2.87 to 5.16. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d24, d26
    1: (4.4, 2.87, 38.4, 0.7, 28.62, 13.4, 4.5, 9.8, 0.991595),
    2: (13.75, 4.03, 15.73, 23.54, 13.8, 1.79, 5.33, 17.35, 0.993966),
    3: (126.0, 6.0, 1.76, 70.65, 1.5, 1.5, 30.67, 10.79, 0.996687),
    4: (5.83, 3.09, 33.62, 5.18, 24.18, 8.97, 5.85, 10.5, 0.998077),
    5: (33.0, 4.78, 6.7, 46.11, 6.14, 1.64, 6.09, 23.84, 1.001715),
    6: (68.24, 5.16, 3.25, 62.26, 2.54, 2.22, 14.53, 22.28, 0.995775),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.98557, 1.18348e-04, -4.37232e-07, -2.02908e-09),
    17: (166.321, 2.36275e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.339, 1.7, (1.8061, 33.3)),  # 1
        (55.193, 4.8, (1.497, 81.5)),
        (-405.444, 0.2, None),
        (57.441, 3.6, (1.7725, 49.6)),
        (290.583, d5, None),  # 5
        (45.04, 1.0, (1.883, 40.8)),
        (8.549, 3.0, None),
        (46.494, 0.8, (1.883, 40.8)),
        (15.757, 2.4, None),
        (-32.583, 0.7, (1.883, 40.8)),  # 10
        (-203.364, 0.2, None),
        (20.052, 2.2, (1.94595, 18)),
        (139.009, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (0.0, d15, None),  # 15
        (10.224, 3.0, (1.58313, 59.4)),
        (-110.324, 3.13, None),
        (33.261, 0.7, (1.84666, 23.9)),
        (10.27, 0.5, None),
        (29.207, 2.0, (1.48749, 70.2)),  # 20
        (-19.306, 0.3, None),
        (0.0, d22, None),
        (21.83, 2.0, (1.48749, 70.2)),
        (87.057, d24, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 25
        (0.0, d26, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
