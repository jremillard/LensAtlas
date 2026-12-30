"""Wide-angle lens, 6 elements, 2.254 mm, f/1.851. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-37.3247, 0.10603, -0.07222, 0.039365, -0.01642, 0.005045, -0.0010843, 0.00015178, -1.2363e-05, 4.5145e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-23.7068, 0.36756, -0.38703, 0.43837, -0.4436, 0.29196, -0.080028, -0.03123, 0.028673, -0.0057092, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.20954, 0.058164, -0.1126, 0.03142, 0.18439, -0.43967, 0.48785, -0.29462, 0.094386, -0.012626, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (5.63067, 0.050557, -0.77706, 9.7877, -72.419, 343.97, -1081.1, 2275.9, -3172.4, 2808.0, -1428.0, 317.45, 0.0, 0.0, 0.0),
    5: (-0.783391, 0.0035327, 0.10478, -1.3225, 10.127, -56.734, 212.89, -453.88, 246.84, 1227.5, -3234.6, 3281.2, -1260.8, 0.0, 0.0),
    6: (0.703698, -0.14821, -0.2582, 5.5049, -54.22, 367.07, -1780.7, 6232.3, -15757.0, 28665.0, -37049.0, 33119.0, -19435.0, 6727.3, -1040.0),
    7: (39.8745, -0.37185, 1.3632, -17.553, 153.9, -890.37, 3558.0, -10102.0, 20670.0, -30553.0, 32303.0, -23808.0, 11610.0, -3365.4, 438.83),
    8: (0.71829, -0.16612, 0.0885, -1.4575, 11.393, -46.387, 120.25, -213.28, 266.97, -238.3, 150.86, -66.196, 19.142, -3.2809, 0.25245),
    9: (6.45781, 0.064573, 0.21708, -3.5242, 19.487, -63.909, 139.68, -213.28, 232.51, -182.15, 101.79, -39.595, 10.187, -1.5581, 0.10724),
    10: (-1.11044, 0.26211, -0.50191, 1.236, -3.0522, 5.8668, -8.1331, 8.0702, -5.7499, 2.9368, -1.0624, 0.26467, -0.042965, 0.004064, -0.00016833),
    11: (-1.04293, -0.21317, 0.24077, -0.276, 0.22944, -0.13141, 0.04995, -0.01123, 0.00063868, 0.00047395, -0.00017795, 3.2219e-05, -3.4059e-06, 2.0148e-07, -5.1804e-09),
    12: (-4.33714, -0.059683, 0.066428, -0.077532, 0.064412, -0.037641, 0.01576, -0.0047951, 0.0010667, -0.00017312, 2.0238e-05, -1.6575e-06, 9.0189e-08, -2.9266e-09, 4.285e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.169, 0.538, 1.5444),  # 1
    (5.283, 0.241, None),
    (2.384, 0.546, 1.6153),
    (3.952, 0.262, None),
    (3.655, 0.822, 1.5444),  # 5
    (-2.471, 0.267, None),
    (12.233, 0.4, 1.67),
    (3.447, 0.172, None),
    (-6.646, 1.262, 1.5444),
    (-0.895, 0.021, None),  # 10
    (1.802, 0.536, 1.64),
    (0.775, 0.839, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.455, None),  # 14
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
