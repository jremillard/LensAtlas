"""Miniature camera lens, 7 elements, 3.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.081086, 0.038645, -0.0044949, 0.0013039, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.13484, 0.091358, -0.024898, 0.0060561, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, 0.10638, -0.067912, -0.0046799, 0.021208, 0.0, 0.0, 0.0, 0.0),
    5: (-4.7521, -0.15145, 0.070156, -0.0017582, 0.011549, 0.0, 0.0, 0.0, 0.0),
    6: (-3.1748, -0.13621, 0.067827, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (14.9612, 0.16299, -0.052089, 0.031466, 0.0015108, 0.0, 0.0, 0.0, 0.0),
    8: (26.8437, 0.061128, 0.015954, 0.016139, 0.0098558, 0.0, 0.0, 0.0, 0.0),
    9: (13.2733, -0.20763, 0.2296, -0.54737, 0.51261, 0.0, 0.0, 0.0, 0.0),
    10: (40.0508, -0.32844, 0.41105, -0.32477, 0.15794, 0.0, 0.0, 0.0, 0.0),
    11: (7.6277, -0.27185, 0.30866, 0.20637, -0.48958, 0.30269, -0.067627, 0.0, 0.0),
    12: (-0.4988, -0.11812, 0.15331, -0.11507, 0.12459, -0.061626, 0.0098888, 0.0, 0.0),
    13: (-15.4003, -0.26578, 0.1311, -0.029759, -0.004835, 0.0054814, -0.0015234, 0.00019, -9.1624e-06),
    14: (-5.3253, -0.12146, 0.057758, -0.01922, 0.0038956, -0.00045369, 2.139e-05, 7.856e-07, -8.8419e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.132, 0.1578, 1.54),  # 1
    (3.9661, 0.01, None),
    (2.1213, 0.3795, 1.55),
    (112.8492, 0.01, None),
    (1.8195, 0.14, 1.67),  # 5
    (1.4602, 0.0644, None),
    (3.703, 0.2424, 1.54),
    (6.7617, 0.4818, None),
    (-3.3054, 0.27, 1.67),
    (-7.1671, 0.0878, None),  # 10
    (-4.6318, 0.5426, 1.55),
    (-1.7723, 0.807, None),
    (2.7062, 0.6067, 1.54),
    (1.2268, 0.4847, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
