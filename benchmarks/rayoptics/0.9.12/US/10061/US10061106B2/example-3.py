"""US10061106B2/example-3: zoom lens, 16 elements, 12.24 to 98 mm, f/4.05 to 4.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25
    1: (12.24, 4.05, 0.6, 35.55, 2.5, 7.06),
    2: (34.63, 4.06, 19.54, 12.43, 10.47, 17.79),
    3: (98.0, 4.07, 48.81, 1.0, 20.67, 17.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.00000248389, 0.0, 1.83226e-08, 0.0),
    7: (0.0, -2.4332e-05, -6.74192e-08, -6.41044e-10),
    11: (0.0, 1.45067e-05, -3.77227e-08, -7.55742e-11),
    12: (0.0, -2.50094e-06, -7.89587e-08, 0.0),
    14: (0.0, -1.41408e-05, -7.04451e-09, -5.75014e-11),
    15: (0.0, 1.62138e-05, 1.81551e-09, 5.18941e-13),
    21: (0.0, -1.22725e-05, 0.0, 0.0),
    22: (0.0, 6.09082e-06, 0.0, 0.0),
    28: (0.0, 7.07861e-06, -2.35096e-08, 3.87003e-11),
}  # fmt: skip


def rows(d5, d12, d22, d25):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.452, 1.7, (1.85478, 24.8)),  # 1
        (63.292, 5.6, (1.497, 81.61)),
        (1583.445, 0.15, None),
        (55.115, 4.12, (1.497, 81.61)),
        (139.913, d5, None),  # 5
        (200.0, 1.8, (1.7432, 49.34)),
        (12.405, 8.3, None),
        (-22.883, 1.2, (1.497, 81.61)),
        (436.314, 3.35, (1.85478, 24.8)),
        (-24.804, 1.12, None),  # 10
        (-17.331, 1.2, (1.7432, 49.34)),
        (-44.808, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (20.62, 4.67, (1.58313, 59.38)),
        (-86.552, 2.65, None),  # 15
        (40.521, 4.55, (1.53172, 48.84)),
        (-41.072, 0.42, None),
        (-276.546, 1.0, (1.90366, 31.32)),
        (13.736, 3.98, (1.497, 81.61)),
        (43.496, 1.0, None),  # 20
        (25.504, 4.39, (1.59201, 67.02)),
        (-44.184, d22, None),
        (202.501, 1.0, (1.883, 40.8)),
        (12.533, 2.19, (1.89286, 20.36)),
        (18.959, d25, None),  # 25
        (36.422, 1.0, (1.92286, 18.9)),
        (31.211, 6.63, (1.497, 81.61)),
        (-31.707, 11.87, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),  # 30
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
