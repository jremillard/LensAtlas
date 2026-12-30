"""Miniature camera lens, 6 elements, 3.97 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.019333, -0.0048609, 0.033022, -0.051321, -0.0056756, 0.078733, -0.068273, 0.0),
    3: (-1.0, -0.012614, 0.034892, -0.052552, -0.031986, 0.025038, -0.0009319, 0.0),
    4: (-18.865, 0.021919, 0.079002, -0.082728, -0.023069, 0.074589, -0.012371, 0.0),
    5: (-20.0, 0.048333, 0.033862, 0.054998, -0.17657, 0.22075, -0.063339, 0.0),
    6: (-3.7323, -0.2127, 0.014567, 0.00043537, -0.067264, 0.039137, 0.016136, 0.0),
    7: (-5.3894, -0.15572, 0.02202, -0.070339, -0.0003641, 0.024575, -0.0067686, 0.0),
    8: (-1.0, -0.055366, -0.034414, 0.021423, -0.053391, -0.048617, 0.078295, -0.021983),
    9: (-0.40919, -0.074569, 0.035365, 0.011442, 0.0017502, -0.011958, -9.851e-05, 0.0029053),
    10: (-1.3319, 0.1054, -0.13526, 0.15073, -0.051895, -0.0065637, 0.0050519, -0.00069434),
    11: (-1.3942, 0.1131, -0.078821, 0.024065, 0.009905, -0.0025925, -0.0024647, 0.00071244),
    12: (-7.3594, -0.22345, 0.077592, -0.041331, 0.021391, -0.0057446, 0.00082618, -5.5299e-05),
    13: (-7.544, -0.07317, 0.025817, -0.0093901, 0.0023767, -0.00038408, 3.363e-05, -1.1577e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.311, None),  # 1
    (1.616, 0.608, 1.544),
    (-52.389, 0.057, None),
    (-3.655, 0.24, 1.634),
    (-65.863, 0.316, None),  # 5
    (4.034, 0.335, 1.535),
    (3.458, 0.248, None),
    (-20.843, 0.65, 1.544),
    (-1.589, 0.197, None),
    (-0.939, 0.267, 1.634),  # 10
    (-1.173, 0.281, None),
    (7.93, 0.74, 1.535),
    (1.547, 0.5, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.334, None),  # 15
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
