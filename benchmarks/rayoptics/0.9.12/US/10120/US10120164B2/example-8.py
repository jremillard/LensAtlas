"""Miniature camera lens, 5 elements, 6.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.4236, 0.012767, -0.00023653, 0.0079518, -0.0095931, 0.0039743, 0.00046827, -0.0010696),
    2: (-1.1121, 0.016509, 0.041558, -0.080037, 0.072043, -0.040839, 0.011523, -0.00098256),
    3: (46.6397, -0.001854, 0.31971, -0.91234, 2.1888, -3.3685, 2.846, -0.97708),
    4: (-13.1682, 0.12686, 0.19752, -0.75622, 2.7975, -5.5681, 5.9202, -2.421),
    5: (-79.3058, -0.13817, 0.020778, 0.037619, 0.018737, -0.24176, 0.49324, -0.24214),
    6: (-0.8715, 0.039543, -0.60526, 1.4393, -2.0188, 1.5047, -0.40127, -0.015379),
    7: (-22.8867, 0.033104, -0.51418, 1.2056, -1.6499, 1.1188, -0.19034, -0.076883),
    8: (37.321, 0.20573, -0.4192, 0.70106, -0.81395, 0.6023, -0.24965, 0.044588),
    9: (50.0, -0.052572, -0.028595, 0.037965, -0.020784, 0.0071057, -0.0014328, 0.0001289),
    10: (9.958, -0.068106, -0.015314, 0.017615, -0.0082337, 0.0021632, -0.00031129, 1.7622e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5214, 1.0114, 1.54),  # 1
    (-6.2206, 0.1439, None),
    (-6.9809, 0.2396, 1.64),
    (2.2899, 0.8158, None),
    (-22.8673, 0.3946, 1.64),  # 5
    (-2.9618, 0.054, None),
    (-1.9916, 0.25, 1.54),
    (-7.723, 1.1531, None),
    (19.587, 0.4655, 1.54),
    (6.4907, 0.8174, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.1447, None),  # 12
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
