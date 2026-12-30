"""Miniature camera lens, 7 elements, 9.542 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.064649, 0.001358278, -0.0001537317, 0.0001520498, -4.144138e-05, 6.312734e-06, -4.305616e-07, 8.86667e-09),
    2: (-7.15663, -0.003143285, 0.000840703, -0.0001133322, -1.780766e-05, 1.3619e-05, -2.475022e-06, 1.45949e-07),
    4: (-89.46824, 0.0003689773, -0.01086803, 0.005229602, -0.001496221, 0.0002595275, -2.472214e-05, 9.370067e-07),
    5: (0.8010624, -0.01972531, -0.0005320992, 0.00083318, -0.0002811037, 5.079297e-05, -4.585964e-06, 1.561873e-07),
    6: (13.57282, 0.0038561, -0.002894203, 0.0007813465, -0.0002147279, 4.02199e-05, -3.710161e-06, 1.33356e-07),
    7: (-0.9621586, 0.01072596, -0.008790456, 0.003233125, -0.000717415, 9.754134e-05, -7.750199e-06, 2.738341e-07),
    8: (46.56054, 0.01070986, -0.007964556, 0.002848458, -0.0005716041, 6.824275e-05, -4.621737e-06, 1.338013e-07),
    9: (-15.06072, -0.002328261, -0.001112969, 0.0003524178, -6.26138e-05, 9.114956e-06, -8.301954e-07, 2.944219e-08),
    10: (-0.8908616, 0.02514134, -0.008683162, 0.001770667, -0.0002367895, 2.032129e-05, -1.025564e-06, 2.270383e-08),
    11: (-0.4153787, 0.01533485, -0.003976145, 0.0006061738, -5.73169e-05, 3.435847e-06, -1.227677e-07, 2.01694e-09),
    12: (-1.440067, -0.01483034, 0.002862703, -0.000383259, 3.23237e-05, -1.903324e-06, 6.751249e-08, -1.00702e-09),
    13: (23.45828, -0.01243722, 0.00305933, -0.0003034689, 1.36657e-05, -2.484401e-07, 1.0898e-10, 3.193e-11),
    14: (-0.02975038, -0.005870219, 0.001800358, -0.0001981376, 1.226012e-05, -4.283668e-07, 7.95193e-09, -6.085e-11),
    15: (-0.3905794, -0.004473415, 0.0003399395, -2.491328e-05, 1.188238e-06, -3.419726e-08, 5.3396e-10, -3.49e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.126953214, 1.214, 1.544),  # 1
    (14.77967651, 0.259, None),
    (0.0, 0.57, None),
    (7.744320593, 0.542, 1.642),
    (4.589392077, 0.44, None),  # 5
    (-27.72740863, 0.922, 1.544),
    (-7.003148313, 0.126, None),
    (-132.5407952, 1.087, 1.544),
    (-8.545788217, 1.661, None),
    (-2.747454197, 0.79, 1.642),  # 10
    (-3.590917294, 0.1, None),
    (6.331804041, 1.192, 1.544),
    (-32.79464874, 1.173, None),
    (-5.604046294, 0.602, 1.544),
    (8.705420907, 0.465, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 1.3, None),  # 17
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
