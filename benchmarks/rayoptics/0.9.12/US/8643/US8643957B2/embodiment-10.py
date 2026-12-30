"""Miniature camera lens, 6 elements, 3.17 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.4853, -0.0049313, 0.25854, -1.1337, 1.1155, 2.0282, -3.6199),
    3: (1.0, -0.048992, -0.035328, 0.37721, -1.2611, 0.66948, -0.34242),
    4: (-1.0, -0.15686, 0.54703, -1.1783, 1.0907, 0.014439, -1.9141),
    5: (-1.0, -0.26283, 0.37025, -0.28678, -0.0040089, -0.27815, 0.11117),
    6: (-15.765, -0.19495, -0.030758, 0.094516, -0.13927, -0.11048, 0.12588),
    7: (1.0, -0.043621, -0.17021, 0.044012, -0.0037349, 0.0033075, 0.0023096),
    8: (-1.7609, 0.35885, -0.88143, 1.1285, -0.92893, 0.59303, -0.19935),
    9: (-2.9553, 0.13545, -0.27205, 0.332, -0.24243, 0.13011, -0.032696),
    10: (1.0, -0.15805, 0.1621, -0.095007, 0.014739, 0.00089022, -0.00022411),
    11: (-5.5602, -0.073743, -0.0090893, 0.10503, -0.085651, 0.026146, -0.0026353),
    12: (-29.482, -0.1367, 0.034528, -0.005888, 0.00066908, 0.00021345, -4.6476e-05),
    13: (-4.6878, -0.079511, 0.024007, -0.0062868, 0.0011006, -0.00012191, 6.0132e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.074, None),  # 1
    (2.213, 0.446, 1.592),
    (22.98, 0.102, None),
    (21.427, 0.211, 1.64),
    (5.214, 0.169, None),  # 5
    (3.675, 0.46, 1.544),
    (-24.449, 0.341, None),
    (-0.851, 0.21, 1.64),
    (-1.484, 0.05, None),
    (5.831, 0.784, 1.544),  # 10
    (-0.986, 0.089, None),
    (2.769, 0.427, 1.535),
    (0.714, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.2, None),  # 15
    (0.0, 0.2, 1.517),
    (0.0, 0.23, None),  # 17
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
