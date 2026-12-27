"""US12645059B2/example-4: zoom lens, 14 elements, 16.488 to 34.049 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d8, d17, d20, d25
    1: (16.488, 4.12, 17.003, 1.974, 3.781, 15.864),
    2: (24.551, 4.12, 6.086, 0.977, 3.878, 27.468),
    3: (34.049, 4.12, 0.113, 0.076, 4.615, 40.874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.4943485e-05, -1.1290771e-07, 4.0636448e-10, -6.2810017e-13, -1.5285963e-16),
    4: (-0.422185, 5.6582471e-06, -1.4993013e-07, -3.6447151e-10, 4.1270077e-12, -2.0561067e-14),
    11: (0.0, 3.872057e-05, 1.1569647e-07, 1.6575319e-09, -2.1311334e-11, 2.3618035e-13),
    16: (0.0, -2.502491e-05, 9.3217317e-09, 2.4712402e-10, -2.2170233e-12, 1.1289063e-14),
    17: (0.0, 4.3635057e-05, -1.6204647e-07, 7.739401e-10, -2.2850571e-12, -2.9035005e-15),
    24: (0.0, 7.1281423e-05, -2.8252503e-07, 1.0631111e-09, -3.2357701e-12, 3.9203312e-15),
    25: (0.0, 3.2343555e-05, -5.2216026e-08, -9.9969435e-11, 2.1709862e-12, -7.7904394e-15),
}  # fmt: skip


def rows(d8, d17, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.94645, 1.875, (1.80996, 47)),  # 1
        (17.46512, 3.75, None),
        (24.01204, 1.75, (1.67763, 57.62)),
        (12.54385, 10.314, None),
        (-34.34395, 1.516, (1.50914, 78.59)),  # 5
        (67.418, 0.315, None),
        (42.48759, 3.821, (1.90366, 31.34)),
        (-94.40639, d8, None),
        (23.86239, 2.091, (1.94235, 27.54)),
        (13.7367, 3.085, (1.7185, 48.14)),  # 10
        (44.86878, 3.128, None),
        (0.0, 1.5, None),  # 12: stop
        (37.32703, 1.511, (1.89153, 36.84)),
        (14.91571, 6.37, (1.53775, 74.7)),
        (-32.04705, 0.653, None),  # 15
        (63.19798, 6.08, (1.51633, 64.06)),
        (-15.00152, d17, None),
        (81.41728, 3.076, (1.92286, 18.9)),
        (-36.28235, 1.068, (1.84584, 35.46)),
        (17.18765, d20, None),  # 20
        (94.48193, 7.398, (1.6516, 58.54)),
        (-13.58684, 0.8, (1.92495, 34.39)),
        (98.57139, 0.378, None),
        (1118.40337, 4.122, (1.55332, 71.68)),
        (-37.80233, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
