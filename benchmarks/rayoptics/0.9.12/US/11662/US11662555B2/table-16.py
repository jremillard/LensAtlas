"""Camera lens, 8 elements, 3.94 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0113, -0.00165, 0.029852, -0.13473, 0.39763, -0.72557, 0.82981, -0.57743, 0.22366, -0.03734),
    3: (-99.0, -0.01025, -0.02202, 0.30846, -1.1674, 2.5186, -3.3066, 2.5892, -1.1112, 0.20176),
    4: (-77.6419, -0.05073, 0.045944, 0.021207, 0.090501, -0.66983, 1.5495, -1.824, 1.1095, -0.2712),
    5: (6.2109, -0.08892, 0.05224, 0.036704, -0.43505, 2.2618, -7.2929, 13.286, -12.613, 4.9079),
    6: (99.0, -0.03456, -0.22615, 1.5404, -8.6145, 28.352, -57.656, 70.976, -48.762, 14.497),
    7: (27.2142, 0.053983, -0.79701, 6.2909, -29.591, 81.088, -132.3, 126.19, -64.968, 13.992),
    8: (58.6444, -0.00227, -0.64703, 5.6862, -26.233, 69.871, -109.67, 99.955, -48.998, 10.017),
    9: (60.7796, -0.08558, -0.51697, 6.0942, -24.894, 53.004, -65.099, 46.718, -18.336, 3.0646),
    10: (73.3811, -0.10722, -0.23712, 4.7639, -19.913, 41.166, -49.009, 34.447, -13.409, 2.2412),
    11: (71.6085, -0.09953, 0.12357, 0.14703, -0.8018, 1.2499, -0.99392, 0.43473, -0.09942, 0.009267),
    12: (-19.85, -0.0279, -0.03974, 0.00123, 0.000524, 0.02456, -0.03063, 0.013787, -0.00215, 0.0),
    13: (-96.4068, 0.068502, -0.13216, 0.067674, -0.01384, -0.00107, 0.000544, 0.000102, -3.2e-05, 0.0),
    14: (-99.0, 0.073459, -0.17628, 0.13953, -0.07765, 0.029854, -0.007, 0.000887, -4.7e-05, 0.0),
    15: (-99.0, 0.052382, -0.12359, 0.08775, -0.03748, 0.009745, -0.00147, 0.000119, -4e-06, 0.0),
    16: (-20.2597, -0.13509, 0.012701, 0.023923, -0.01275, 0.003097, -0.00041, 2.86e-05, -8.2e-07, 0.0),
    17: (-0.7801, -0.222, 0.10311, -0.03915, 0.010119, -0.00167, 0.000166, -9e-06, 2.07e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4729, None),  # 1
    (1.5205, 0.6468, 1.55),
    (7.5661, 0.1153, None),
    (5.7999, 0.2517, 1.67),
    (3.1406, 0.2522, None),  # 5
    (-1000.0, 0.3225, 1.55),
    (-5.5173, 0.025, None),
    (-7.8566, 0.2198, 1.65),
    (-8.7, 0.025, None),
    (-9.948, 0.2, 1.66),  # 10
    (36.2813, 0.3146, None),
    (4.9205, 0.325, 1.67),
    (6.4535, 0.1517, None),
    (11.3809, 0.4489, 1.66),
    (4.592, 0.0911, None),  # 15
    (2.279, 0.6798, 1.54),
    (1.6635, 0.3044, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2827, None),  # 19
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
