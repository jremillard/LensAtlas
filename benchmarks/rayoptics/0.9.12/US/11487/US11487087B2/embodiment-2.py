"""Miniature camera lens, 8 elements, 4.29 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.23412, -0.0172, 0.051486, -0.090797, 0.11613, -0.11361, 0.07748, -0.033229, 0.0079327, -0.00079969),
    2: (-4.3046, -0.0071479, -0.36053, 1.2679, -2.1225, 2.0728, -1.2456, 0.45519, -0.093017, 0.0081605),
    3: (-2.3754, 0.063933, -0.79778, 2.4358, -3.9872, 3.9465, -2.4438, 0.9287, -0.19845, 0.018267),
    4: (-1.1331, 0.033649, -0.39156, 1.0571, -1.5328, 1.3033, -0.65702, 0.18499, -0.023986, 0.0006233),
    5: (0.3158, -0.098569, 0.22794, -0.72468, 1.4615, -1.7887, 1.3388, -0.60111, 0.14877, -0.015584),
    6: (-2.7279, 0.034538, -0.52593, 1.3691, -2.0069, 1.851, -1.0983, 0.40697, -0.085623, 0.0078049),
    7: (-1.5228, 0.089354, -0.56403, 1.3269, -1.8412, 1.6259, -0.92584, 0.32855, -0.065917, 0.0056962),
    8: (5.4079, -0.053624, 0.04572, -0.033614, -0.020123, 0.070082, -0.067068, 0.031566, -0.0074103, 0.00069289),
    9: (-3.7422, -0.095096, 0.064137, -0.07609, 0.088364, -0.065002, 0.029198, -0.0078252, 0.0011514, -7.1672e-05),
    10: (-59.587, -0.10178, 0.21445, -0.37547, 0.3995, -0.26229, 0.10865, -0.027726, 0.0039738, -0.0002442),
    11: (-16.336, -0.097915, 0.18585, -0.25655, 0.22662, -0.12937, 0.046753, -0.010271, 0.001246, -6.3742e-05),
    12: (-10.477, -0.15049, 0.12698, -0.092668, 0.053225, -0.022143, 0.0059833, -0.00094747, 7.7144e-05, -2.3687e-06),
    13: (-2.9969, -0.07759, 0.098002, -0.092762, 0.056949, -0.023691, 0.006249, -0.00098058, 8.325e-05, -2.9457e-06),
    14: (-99.497, 0.10772, -0.058751, 0.022593, -0.0088972, 0.002471, -0.00040235, 3.5998e-05, -1.5729e-06, 2.3418e-08),
    15: (20.45, -0.098728, 0.013543, 0.0068046, -0.0030427, 0.00058135, -6.503e-05, 4.5077e-06, -1.8445e-07, 3.4735e-09),
    16: (-3.0758, -0.090387, 0.030188, -0.0077798, 0.0016926, -0.00028227, 3.1708e-05, -2.2009e-06, 8.4935e-08, -1.3939e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.818, 0.466, 1.545),  # 1
    (3.777, 0.047, None),
    (2.116, 0.261, 1.6701),
    (2.004, 0.274, None),
    (3.316, 0.28, 1.6359),  # 5
    (2.374, 0.051, None),
    (2.817, 0.586, 1.545),
    (12.776, 0.202, None),
    (4.214, 0.289, 1.545),
    (5.693, 0.5, None),  # 10
    (6.246, 0.344, 1.6359),
    (2.68, 0.084, None),
    (1.709, 0.569, 1.545),
    (-28.333, 0.801, None),
    (-15.992, 0.288, 1.5346),  # 15
    (2.915, 0.311, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.373, None),  # 18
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
