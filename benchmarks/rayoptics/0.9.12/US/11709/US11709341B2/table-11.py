"""Wide-angle lens, 6 elements, 1.43 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.071  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-54.1107, 0.27413, -0.29728, 0.23586, -0.13026, 0.049579, -0.012674, 0.0020734, -0.00019605, 8.1658e-06),
    2: (6.8303, 0.85517, -2.5502, 8.6075, -21.572, 36.088, -38.763, 25.61, -9.4424, 1.4807),
    3: (0.264, 0.0077425, 0.039903, -0.44006, 3.3108, -13.052, 28.887, -36.133, 23.511, -6.1465),
    4: (1.9311, 0.10356, 0.1118, 0.36045, -9.8732, 81.591, -337.55, 735.61, -811.28, 358.34),
    6: (-8.4481, 0.05396, -2.643, 68.59, -1082.2, 10220.0, -59388.0, 207470.0, -399770.0, 326090.0),
    7: (3.3521, -0.28677, 0.69502, -6.192, 43.302, -221.37, 717.7, -1398.8, 1489.0, -667.85),
    8: (36.582, -0.66947, 2.1962, -18.144, 92.538, -282.97, 508.11, -498.9, 208.96, -1.9791),
    9: (71.4083, -0.28029, 0.075982, 0.79367, -1.747, -0.35877, 5.9023, -8.4863, 5.1344, -1.1732),
    10: (99.0, -0.11349, 0.56369, -1.1093, 0.91019, -0.15313, -0.25525, 0.18792, -0.051833, 0.0052882),
    11: (-0.1133, -0.45025, 1.5978, -3.6337, 5.7879, -6.0802, 4.0502, -1.6301, 0.36031, -0.033554),
    12: (-3.4376, -0.065456, -0.46094, 0.58138, -0.3342, 0.10585, -0.018936, 0.0017938, -7.035e-05, 8.2305e-08),
    13: (-1.8757, -0.30451, 0.15684, -0.052432, 0.010794, 0.00021624, -0.0010501, 0.0003089, -3.7546e-05, 1.6868e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.2119, 0.2508, 1.55),  # 1
    (3.324, 0.6598, None),
    (1.3837, 0.4803, 1.68),
    (1.8171, 0.3476, None),
    (0.0, 0.01, None),  # 5
    (2.7811, 0.7325, 1.55),
    (-1.7526, 0.2421, None),
    (-5.003, 0.2212, 1.68),
    (-50.0, 0.038, None),
    (68.6026, 0.7495, 1.55),  # 10
    (-1.892, 0.4517, None),
    (0.6694, 0.2734, 1.55),
    (0.5799, 0.502, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1596, None),  # 15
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
