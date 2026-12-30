"""Miniature camera lens, 6 elements, 3.55 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.98957, -0.011744, -0.025264, 0.10621, -0.27766, 0.3135, -0.1452, 0.0),
    3: (5.0, -0.023122, -0.018217, -0.012955, -0.039843, 0.038144, -0.049757, 0.0),
    4: (-1.0, -0.13629, -0.15385, 0.49216, -0.8666, 0.70899, -0.29866, 0.0),
    5: (-29.959, -0.044271, -0.068279, 0.1354, -0.12884, 0.060404, -0.015945, 0.0),
    6: (-1.0, -0.037049, 0.040192, -0.15958, 0.18969, -0.09092, 0.016393, 0.0),
    7: (-4.0961, -0.083924, 0.021319, 0.018398, -0.043668, 0.019817, 0.001809, 0.0),
    8: (-1.7628, 0.08944, -0.087666, 0.13789, -0.10971, 0.044798, -0.0079464, 0.0),
    9: (-1.4652, -0.013627, 0.056016, -0.041123, 0.026258, -0.0086298, 0.00094345, 0.0),
    10: (-17.793, 0.047091, -0.05051, 0.0011873, 0.008245, -0.0038202, 0.0006883, -4.1278e-05),
    11: (-28.349, 0.14978, -0.13389, 0.051896, -0.012124, 0.0016706, 0.00011459, 2.4731e-06),
    12: (-9.2949, -0.093775, -0.0058337, 0.012558, -0.0031319, 0.00035791, -1.9551e-05, 3.8474e-07),
    13: (-4.0403, -0.083502, 0.021426, -0.0033151, 0.00033478, -2.6905e-05, 1.8262e-06, -5.7418e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.193, None),  # 1
    (2.0, 0.564, 1.57),
    (7.154, 0.34, None),
    (-19.506, 0.232, 1.639),
    (4.204, 0.087, None),  # 5
    (13.896, 0.611, 1.57),
    (-2.17, 0.54, None),
    (-0.92, 0.27, 1.639),
    (-1.255, 0.03, None),
    (2.666, 0.6, 1.535),  # 10
    (22.952, 0.2, None),
    (1.574, 0.435, 1.535),
    (0.939, 0.6, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.358, None),  # 15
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
