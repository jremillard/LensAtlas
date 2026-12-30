"""Miniature camera lens, 7 elements, 3.975 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3285.4, -0.015513, 0.00098318, 0.0038499, 0.0068767, -0.0059515, 0.0012455, 0.0),
    2: (-4.6779, -0.020156, 0.0068194, 0.012429, 0.0045689, -0.0055578, 0.0021575, 0.0),
    3: (-2.4989, -0.0041647, -0.0025426, -0.010662, -0.00047812, 0.0089915, -0.0052228, 0.0),
    4: (-9.9771e+38, -0.053277, -0.014026, -0.00486, -0.0014766, 0.0074804, -0.001646, -0.0015531),
    5: (0.0, -0.0045324, 0.00712, -0.0005228, -0.0017332, 0.0041227, 0.00083072, -0.00052131),
    6: (0.0, 0.013026, 0.0040094, 0.0014673, -0.00034821, -0.0030635, 0.00322, 0.00058396),
    7: (-10.364, -0.1156, -0.0049697, -0.029339, 0.012513, 0.0062956, -0.0040129, -0.0014009),
    8: (7.9476, -0.079215, -0.0055014, 0.0011641, -0.00042033, 0.00026648, 0.0, 0.0),
    9: (6.2956, 0.00099011, 0.016818, -0.0083531, -5.5426e-05, 0.0005059, 0.0, 0.0),
    10: (-3.3771, -0.062429, 0.018485, -0.0022042, 0.00031241, 0.0, 0.0, 0.0),
    11: (6.9952, -0.024655, 0.001615, 8.7073e-05, -1.5856e-05, 0.0, 0.0, 0.0),
    12: (-1.0061, -0.0016848, -0.00017912, -2.1847e-05, -2.6872e-06, 0.0, 0.0, 0.0),
    13: (-1.1023, -0.00078307, -0.00015871, -6.3647e-06, 1.4272e-06, 0.0, 0.0, 0.0),
    14: (-5.1012, -0.011451, 0.0019115, -0.00020204, 8.7954e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (80.485, 0.18, 1.6713),  # 1
    (7.316, 0.13, None),
    (2.29, 0.598, 1.5445),
    (86.062, 0.08, None),
    (2.429, 0.304, 1.7992),  # 5
    (2.575, 0.568, None),
    (9.217, 0.405, 1.6713),
    (4.414, 0.351, None),
    (-6.634, 1.049, 1.5352),
    (-1.099, 0.02, None),  # 10
    (7.706, 0.217, 1.5352),
    (5.031, 0.1, None),
    (5.89, 0.605, 1.5352),
    (1.147, 1.0, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.066, None),  # 16
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
