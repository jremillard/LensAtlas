"""Miniature camera lens, 6 elements, 4.216 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.485266, -0.05044962, 0.2284568, -0.4438802, 0.51134, -0.3212543, 0.1341251, -0.06192107, 0.02696919),
    3: (47.92535, -0.001350735, -0.02604294, 0.06179051, -0.007299938, -0.0171178, -0.00441555, 0.01156494, 0.0005483393),
    4: (-5.808875, 0.03700628, -0.2896247, 0.6454663, -0.9678768, 0.9656284, -0.6021492, 0.2168046, -0.04668295),
    5: (-20.90603, 0.05821098, -0.08001037, 0.5566437, -1.220848, 1.337199, -0.7706932, 0.2140498, -0.02327551),
    6: (1.31626, 0.03061448, -0.0937024, -0.07909435, 0.5319752, -0.801851, 0.5271437, -0.1231141, -0.0003332056),
    7: (-33238.01, -0.186814, 0.9170755, -2.68906, 4.790919, -5.60895, 4.249287, -1.924759, 0.3995238),
    8: (9.24513, -0.0267635, 0.03891735, 0.05960856, -0.3350216, 0.4196185, -0.2203374, 0.03075581, 0.003897703),
    9: (-11.89811, 0.2855957, -0.3908204, -0.08230664, 0.2780919, -0.1268654, 0.04538595, -0.02233627, 0.004620578),
    10: (-37.69288, 0.3324415, -0.2110745, -0.2354438, 0.1308189, 0.05821255, -0.03126881, -0.004414368, 0.002428079),
    11: (-51.39519, 0.200957, -0.1215653, -0.1245869, 0.05805318, 0.02501876, -0.0104917, -0.001561444, 0.0006329665),
    12: (67.01886, 0.1617696, -0.4880019, 0.2705158, -0.005022005, -0.04466006, 0.0214469, -0.005249028, 0.0005577392),
    13: (-7.002671, 0.05858718, -0.2628532, 0.2289331, -0.0799614, 0.0009149897, 0.008073035, -0.002436329, 0.0002399016),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.169, None),  # 1
    (1.8844, 0.649, 1.53391),
    (15.765, 0.1, None),
    (5.1724, 0.354, 1.63351),
    (2.1887, 0.311, None),  # 5
    (4.8121, 0.539, 1.53391),
    (85.1822, 0.42, None),
    (-7.7531, 0.815, 1.53391),
    (-1.3596, 0.171, None),
    (-2.0916, 0.604, 1.63351),  # 10
    (-3.7728, 0.221, None),
    (-58.0006, 0.417, 1.53391),
    (2.0636, 0.3, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.433, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
