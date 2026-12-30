"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0781, -3.3e-05, -0.00038, -0.00132, 0.001885, -0.00112, 0.0, 0.0),
    3: (-99.0, -0.03406, 0.16155, -0.17972, 0.090023, -0.01741, 0.0, 0.0),
    4: (2.7268, -0.07306, 0.28158, -0.2951, 0.14921, -0.03013, 0.0, 0.0),
    5: (0.2266, -0.02607, 0.229, -0.21304, 0.20822, -0.1024, 0.0, 0.0),
    6: (6.8529, 0.034922, 0.10536, 0.030041, 0.038359, -0.02373, 0.0, 0.0),
    7: (-1.9287, 0.049369, -0.00438, 0.27969, -0.3353, 0.3126, 0.0, 0.0),
    8: (-99.0, -0.22039, -0.21, 0.11998, 0.18118, -0.23412, 0.0, 0.0),
    9: (-31.7901, -0.09882, -0.25617, 0.40034, -0.24276, 0.05741, 0.0, 0.0),
    10: (9.8273, -0.02354, 0.11236, -0.07767, 0.020927, -0.00214, 0.0, 0.0),
    11: (-99.0, -0.02963, 0.17046, -0.10765, 0.027372, -0.00265, 0.0, 0.0),
    12: (-47.552, -0.24012, 0.18785, -0.11397, 0.044626, -0.00966, 0.001082, -5.0674e-05),
    13: (99.0, -0.1692, 0.08613, -0.03223, 0.004179, 0.001334, -0.00057, 6.1371e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6178, None),  # 1
    (1.5523, 0.96, 1.55),
    (-18.0698, 0.05, None),
    (22.9399, 0.23, 1.67),
    (2.9739, 0.3404, None),  # 5
    (4.1947, 0.2393, 1.55),
    (2.5304, 0.4015, None),
    (286.4851, 0.23, 1.55),
    (4.3026, 0.0637, None),
    (6.4623, 0.2886, 1.65),  # 10
    (-37.1933, 1.327, None),
    (-3.6274, 0.5094, 1.55),
    (1000.0, 0.2605, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3995, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
