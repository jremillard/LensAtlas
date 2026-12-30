"""Miniature camera lens, 6 elements, 3.56 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.054131, 0.012595, 0.040438, 0.067684, -0.47221, 0.93712, -0.64752, 0.0),
    2: (28.065, 0.01876, 0.03297, -0.26971, 0.67333, -0.88682, 0.26609, 0.0),
    4: (-5.0966, 0.021939, 0.18796, -1.0531, 2.1544, -2.6884, 1.2648, 0.0),
    5: (-90.0, -0.072363, 0.41831, -1.1158, 1.7703, -1.7284, 0.73834, 0.0),
    6: (-5.2304, -0.25714, 0.28465, -0.50141, 0.62309, -0.47903, 0.15915, 0.0),
    7: (1.0, -0.12494, -0.010601, 0.012253, -0.0040456, 0.0033522, 0.0, 0.0),
    8: (0.14838, -0.022111, 0.01536, -0.021172, -7.7224e-05, -3.0239e-09, 0.0, 0.0),
    9: (0.66757, -0.0055523, -0.015995, 0.00871, 0.0047037, -0.0016699, 0.0, 0.0),
    10: (-0.43146, -0.020471, -0.13824, -0.010187, 0.26145, -0.17846, 0.035322, 0.0),
    11: (-1.0245, 0.12358, -0.20637, 0.10851, 0.019382, -0.019091, 0.0025135, 0.0),
    12: (-81.014, -0.124, -0.10171, 0.20694, -0.1417, 0.047814, -0.007897, 0.00051034),
    13: (-4.4852, -0.13494, 0.068124, -0.021981, 0.0040875, -0.00045986, 2.9808e-05, -8.2094e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.585, 0.426, 1.535),  # 1
    (10.064, 0.054, None),
    (0.0, 0.261, None),
    (-2.91, 0.22, 1.65),
    (-35.714, 0.116, None),  # 5
    (4.703, 0.438, 1.544),
    (-4.39, 0.17, None),
    (-2.42, 0.25, 1.583),
    (-3.287, 0.257, None),
    (-1.913, 0.58, 1.544),  # 10
    (-0.984, 0.27, None),
    (3.709, 0.466, 1.535),
    (0.92, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.466, None),  # 15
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
