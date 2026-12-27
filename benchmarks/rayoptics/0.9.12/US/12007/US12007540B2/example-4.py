"""US12007540B2/example-4: zoom lens, 17 elements, 72.094 to 291.237 mm, f/4.11 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d27
    1: (72.094, 4.11, 2.0, 17.857, 12.579, 2.762, 2.467),
    2: (127.837, 5.12, 20.536, 5.119, 5.998, 9.343, 14.07),
    3: (291.237, 5.77, 69.246, 1.556, 13.672, 1.669, 32.676),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -4.0329397e-06, -2.994625e-07, 2.0050489e-08, 3.3709556e-09, -2.8068678e-10, -7.6798252e-12, 9.1678054e-13),
    15: (0.0, 8.7484339e-06, -1.8228946e-07, -8.8408156e-09, 5.69254e-09, -2.9622932e-10, -1.599905e-11, 1.2516046e-12),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (175.26117, 2.0, (1.6727, 32.1)),  # 1
        (85.06607, 5.601, (1.48749, 70.44)),
        (-2696.45183, 0.15, None),
        (103.8497, 4.518, (1.48749, 70.44)),
        (3288.48649, d5, None),  # 5
        (139.335, 1.0, (1.51633, 64.14)),
        (53.34289, 4.168, (1.59282, 68.62)),
        (-138.85038, 4.725, None),
        (-338.7883, 1.01, (1.755, 52.32)),
        (18.49718, 3.388, (1.85896, 22.73)),  # 10
        (33.26072, 4.092, None),
        (-32.57949, 1.0, (1.83481, 42.74)),
        (-617.14849, d13, None),
        (29.88691, 5.667, (1.4971, 81.56)),
        (-94.36738, 0.15, None),  # 15
        (43.56314, 1.0, (1.834, 37.21)),
        (21.30614, 7.01, (1.497, 81.54)),
        (-52.27336, 5.107, None),
        (0.0, d19, None),  # 19: stop
        (24.80187, 1.0, (1.85896, 22.73)),  # 20
        (15.47758, 4.853, (1.62004, 36.26)),
        (604.58203, d22, None),
        (59.46758, 1.0, (1.8515, 40.78)),
        (14.54075, 2.23, None),
        (-377.81871, 1.0, (1.51633, 64.14)),  # 25
        (10.92511, 3.169, (1.58144, 40.75)),
        (71.97016, d27, None),
        (-61.70062, 2.505, (1.71736, 29.52)),
        (-33.29, 32.417, None),
        (0.0, 2.85, (1.54763, 54.99)),  # 30
        (0.0, 1.083, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
