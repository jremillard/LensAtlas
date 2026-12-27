"""US10634874B2/example-4: zoom lens, 24 elements, 8.09 to 195 mm, f/1.87 to 3.02. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (8.09, 1.87, 1.16, 49.16, 9.67, 37.18),
    2: (61.33, 1.87, 44.08, 3.02, 13.4, 36.67),
    3: (195.0, 3.02, 52.21, 2.48, 1.24, 41.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.7723081e-08, 2.0841633e-12, 6.7516536e-15, -1.6734981e-18),
    13: (0.0, 4.5983467e-06, -8.2873647e-09, 5.9168928e-11, -2.1185858e-13),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-137.2092, 2.0, (1.8061, 33.27)),  # 1
        (320.4925, 0.7711, None),
        (284.9192, 10.237, (1.43387, 95.18)),
        (-170.4819, 0.1198, None),
        (-15036.7175, 6.646, (1.43875, 94.66)),  # 5
        (-171.5068, 7.44, None),
        (168.4192, 8.9092, (1.43387, 95.18)),
        (-248.2578, 0.1199, None),
        (108.6573, 8.8054, (1.53775, 74.7)),
        (-720.1703, 0.6, None),  # 10
        (53.0748, 4.7247, (1.6956, 59.05)),
        (76.5961, d12, None),
        (74.6433, 0.9, (2.001, 29.13)),
        (13.9147, 5.8013, None),
        (-47.4884, 0.7448, (1.816, 46.57)),  # 15
        (741.4472, 5.4952, (1.84666, 23.78)),
        (-14.2137, 0.735, (1.95375, 32.32)),
        (208.6519, 0.5446, None),
        (36.7764, 3.4335, (1.84666, 23.78)),
        (-57.0576, 0.7352, (1.8485, 43.79)),  # 20
        (189.5427, d21, None),
        (-27.8699, 0.7448, (1.834, 37.34)),
        (48.2753, 2.0211, (1.95906, 17.47)),
        (-712.374, d24, None),
        (0.0, 2.0367, None),  # 25: stop
        (-239.1234, 3.5024, (1.58144, 40.75)),
        (-35.7306, 0.12, None),
        (257.3254, 3.1118, (1.56883, 56.04)),
        (-87.9024, 0.12, None),
        (52.7874, 5.9005, (1.51633, 64.14)),  # 30
        (-46.038, 2.0988, (1.95375, 32.32)),
        (-828.9312, d32, None),
        (335.2076, 3.7766, (1.62004, 36.26)),
        (-58.177, 3.4069, None),
        (41.4401, 6.1252, (1.48749, 70.24)),  # 35
        (-58.7105, 1.1208, (1.95375, 32.32)),
        (31.5289, 1.3785, None),
        (36.732, 7.9798, (1.53775, 74.7)),
        (-26.0074, 1.2412, (1.8485, 43.79)),
        (-84.3243, 0.8502, None),  # 40
        (72.0921, 5.0609, (1.58144, 40.75)),
        (-45.8872, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 5.4189, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 45
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.0175, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
