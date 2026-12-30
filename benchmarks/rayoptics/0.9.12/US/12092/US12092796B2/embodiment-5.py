"""Miniature camera lens, 7 elements, 6.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0006, -0.00748, 0.006625, -0.02386, 0.035649, -0.03173, 0.017012, -0.00542, 0.000934, -6.7e-05),
    3: (-11.7688, 0.033239, -0.09173, 0.29124, -0.44586, 0.39186, -0.21116, 0.069076, -0.0126, 0.000983),
    4: (6.5238, 0.022926, -0.25553, 0.75877, -1.1935, 1.1178, -0.65179, 0.23339, -0.04704, 0.004087),
    5: (0.6454, 0.016982, 0.007087, -0.04071, 0.090511, -0.14074, 0.10935, -0.03274, -0.00121, 0.001612),
    6: (99.0, 0.096638, 0.37045, -1.2202, 2.2324, -2.4836, 1.6876, -0.66384, 0.1336, -0.01002),
    7: (-69.1794, 0.059882, 0.66275, -2.4242, 5.3795, -7.4612, 6.4826, -3.382, 0.96261, -0.11551),
    8: (4.6386, 0.016643, 0.42871, -1.8495, 5.0091, -8.6286, 9.3618, -6.1511, 2.2307, -0.34245),
    9: (1.2651, 0.009753, -0.07533, 0.23323, -0.46987, 0.46918, -0.16483, -0.07761, 0.08053, -0.01902),
    10: (-99.0, -0.16956, -0.06138, 0.014557, -0.73524, 3.2654, -6.5782, 7.1528, -4.0938, 0.97631),
    11: (53.0993, -0.0675, -0.2717, 0.94805, -2.2252, 3.4853, -3.3123, 1.7995, -0.48105, 0.039886),
    12: (0.1101, 0.19072, -0.20227, 0.24271, -0.65661, 1.0066, -0.80588, 0.35025, -0.07841, 0.007088),
    13: (-32.0167, 0.033326, 0.26007, -0.53713, 0.46693, -0.23128, 0.067615, -0.01089, 0.000739, 1.96e-06),
    14: (-53.578, -0.13432, 0.30197, -0.27744, 0.1315, -0.03798, 0.007782, -0.00124, 0.000137, -7e-06),
    15: (-99.0, -0.2362, 0.26668, -0.23265, 0.12919, -0.04371, 0.007743, -0.00029, -0.00011, 1.15e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8989, None),  # 1
    (1.9128, 1.1837, 1.55),
    (-10.464, 0.0302, None),
    (5.5248, 0.2, 1.67),
    (3.0304, 0.1417, None),  # 5
    (-14.0859, 0.2, 1.66),
    (25.1331, 0.0744, None),
    (3.316, 0.4654, 1.55),
    (3.2167, 0.6566, None),
    (-83.5141, 0.2, 1.61),  # 10
    (8.327, 1.112, None),
    (-1.951, 0.2, 1.55),
    (-2.7686, 0.1493, None),
    (-3.2207, 0.6867, 1.67),
    (-412.7738, 0.05, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.1299, None),  # 17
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
