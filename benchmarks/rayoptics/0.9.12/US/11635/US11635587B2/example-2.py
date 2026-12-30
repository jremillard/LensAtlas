"""Miniature camera lens, 7 elements, 6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.008659805, 0.0398468, -0.08600588, 0.1160771, -0.09941662, 0.05436623, -0.0184082, 0.003520965, -0.0002922635),
    3: (0.0, -0.02115791, -0.00692493, 0.06110782, -0.103878, 0.1016046, -0.06193053, 0.02308273, -0.004798549, 0.0004228235),
    4: (0.0, -0.02394471, 0.01566713, 0.04911377, -0.1107711, 0.1233596, -0.08244983, 0.03327145, -0.007414933, 0.0006973783),
    5: (0.0, 0.0006776405, 0.006732392, 0.08270538, -0.2261395, 0.336744, -0.3042983, 0.1664197, -0.05053824, 0.006597329),
    6: (0.0, -0.03401783, -0.07323921, 0.1925657, -0.3216354, 0.3491313, -0.2500637, 0.1142403, -0.03004843, 0.003468647),
    7: (0.0, -0.03150289, -0.0376494, 0.05750398, -0.04624596, 0.0142959, 0.006285879, -0.006722787, 0.002128183, -0.000240254),
    8: (0.0, 0.02276415, -0.1005609, 0.1310412, -0.1130312, 0.06447965, -0.02267655, 0.004684227, -0.0005206481, 2.396016e-05),
    9: (0.0, 0.09660862, -0.2078428, 0.1938508, -0.1154473, 0.04604788, -0.01176352, 0.001818205, -0.0001540798, 5.47e-06),
    10: (0.0, 0.1181149, -0.2250105, 0.1806097, -0.08531582, 0.02614711, -0.005263986, 0.0006700304, -4.870267e-05, 1.534326e-06),
    11: (15.75631, 0.03742618, -0.1094823, 0.08767225, -0.03790016, 0.01021021, -0.001756486, 0.0001869092, -1.117287e-05, 2.861525e-07),
    12: (0.0, 0.007230874, -0.03384261, 0.01737918, -0.006283319, 0.001581934, -0.0002679972, 2.864472e-05, -1.709518e-06, 4.286808e-08),
    13: (0.0, 0.03385297, -0.01796568, 0.003902453, -0.0006720338, 9.416346e-05, -1.043472e-05, 8.337239e-07, -3.927643e-08, 7.78379e-10),
    14: (0.0, -0.1222202, 0.06226629, -0.01789503, 0.003067764, -0.0003254921, 2.170097e-05, -8.883978e-07, 2.045422e-08, -2.030599e-10),
    15: (-12.34749, -0.05749816, 0.02176425, -0.004977587, 0.000670894, -5.386425e-05, 2.455177e-06, -5.285235e-08, 1.014102e-10, 9.9276e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7346, None),  # 1
    (2.0991, 0.9006, 1.544),
    (7.7551, 0.0877, None),
    (14.273, 0.3, 1.671),
    (5.6046, 0.4632, None),  # 5
    (17.2323, 0.3024, 1.671),
    (14.6493, 0.3266, None),
    (-15.286, 0.5154, 1.544),
    (-5.6101, 0.2071, None),
    (-7.7429, 0.35, 1.614),  # 10
    (-13.3466, 0.4727, None),
    (4.3358, 0.4936, 1.535),
    (26.3323, 0.8144, None),
    (-46.2684, 0.4885, 1.535),
    (2.4126, 0.5, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.3733, None),  # 17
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
