"""Zoom lens, 23 elements, 8.18 to 180.787 mm, f/1.85 to 2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.357, 0.688, 69.208, 9.388, 32.854),
    2: (48.949, 3.001, 9.059, 13.185, 39.301),
    3: (66.813, 0.208, 3.263, 1.903, 41.308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -2.4107862e-07, 6.6204043e-10, -1.7130024e-12, 2.6402399e-15, -2.5718336e-18, 1.5907804e-21, -6.0511891e-25, 1.2894778e-28, -1.1769665e-32),
    11: (0.0, 6.8498898e-08, -4.5258348e-10, 1.2570427e-12, -2.1935914e-15, 2.4847262e-18, -1.8384395e-21, 8.5035347e-25, -2.1903144e-28, 2.3015675e-32),
    13: (0.0, 1.7571788e-06, -6.459845e-09, -1.5013996e-10, 4.2178872e-12, -4.4493537e-14, 2.0629067e-16, -1.1883197e-19, -2.2780455e-21, 5.7066079e-24),
    25: (0.0, 1.7765879e-06, -1.4254936e-07, 6.2125206e-09, -1.6284104e-10, 2.6654383e-12, -2.7438886e-14, 1.7252189e-16, -6.0507337e-19, 9.0707385e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-242.16434, 2.0, 1.8061),  # 1
        (173.934, 4.173, None),
        (272.29046, 13.395, 1.437),
        (-162.21076, 0.12, None),
        (-8742.13697, 6.525, 1.43387),  # 5
        (-207.09108, 10.052, None),
        (111.38647, 5.652, 1.43387),
        (215.11569, 0.919, None),
        (123.03541, 14.053, 1.43387),
        (-183.12985, 0.348, None),  # 10
        (72.29848, 4.311, 1.804),
        (107.76577, d12, None),
        (163.71211, 0.8, 2.001),
        (19.42359, 4.859, None),
        (-77.10953, 0.8, 1.90043),  # 15
        (66.58048, 1.211, None),
        (-297.83021, 6.804, 1.89286),
        (-14.78641, 1.0, 1.90043),
        (-3067.67451, d19, None),
        (49.41699, 3.481, 1.60189),  # 20
        (-55.88589, 1.0, 1.67898),
        (-117.64884, d22, None),
        (-29.16163, 0.81, 1.78695),
        (41.44742, 2.843, 1.89286),
        (-652.12092, d25, None),  # 25
        (0.0, 2.0, None),
        (19851.88864, 4.053, 1.91082),
        (-45.72411, 1.827, None),
        (73.12128, 7.093, 1.53277),
        (-35.3999, 0.8, 2.0),  # 30
        (-120.36912, d31, None),
        (351.81506, 4.185, 1.54293),
        (-44.74539, 0.167, None),
        (61.00684, 5.258, 1.53388),
        (-45.60702, 0.827, 1.95375),  # 35
        (50.45295, 0.86, None),
        (64.25792, 7.023, 1.62331),
        (-28.11406, 0.81, 1.91082),
        (-147.46395, 1.218, None),
        (90.44283, 9.761, 1.75179),  # 40
        (-68.35612, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 11.194, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
