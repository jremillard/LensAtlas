"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0509, -0.00919, 0.004555, -0.0429, 0.10885, -0.18016, 0.1849, -0.11529, 0.039512, -0.00568),
    2: (1.5572, 0.048469, -0.06746, 0.084566, 0.13737, -0.66071, 1.0128, -0.80084, 0.33167, -0.05726),
    3: (99.0, 0.053242, -0.04764, -0.00028, 0.62066, -1.9816, 2.9363, -2.3869, 1.0403, -0.19229),
    4: (5.156, 0.029198, 0.11306, -0.73877, 3.5116, -9.37, 14.816, -14.024, 7.3973, -1.6871),
    5: (4.386, 0.092101, -0.07423, 0.941, -4.0718, 11.694, -21.313, 23.72, -14.623, 3.8514),
    6: (-3.2414, 0.044875, -0.15691, 1.458, -7.6674, 25.977, -55.209, 71.191, -50.833, 15.51),
    7: (-75.2453, -0.16322, -0.41522, 1.8788, -8.9533, 26.315, -50.536, 60.769, -42.19, 13.002),
    8: (8.1685, -0.11062, -0.32477, 1.3244, -4.5917, 10.255, -14.096, 11.601, -5.2997, 1.0527),
    9: (3.263, 0.05739, -0.13901, 0.70088, -2.2748, 4.7617, -5.9745, 4.3081, -1.6439, 0.25712),
    10: (-93.3431, 0.052428, 0.033294, -0.06576, 0.049124, -0.04959, 0.04383, -0.02229, 0.005795, -0.00061),
    11: (-21.6676, -0.07848, 0.035531, -0.0052, -9.7e-06, 0.000166, -5.7e-05, 1.23e-05, -1.5e-06, 7.52e-08),
    12: (-12.1386, -0.04707, -0.00349, 0.005918, -0.00176, 0.000102, 4.76e-05, -1.4e-05, 2.09e-06, -1.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5521, 0.9171, 1.55),  # 1
    (-9.2046, 0.05, None),
    (92.8171, 0.2287, 1.67),
    (3.4734, 0.3192, None),
    (11.3211, 0.2456, 1.55),  # 5
    (4.3856, 0.4576, None),
    (-11.4784, 0.3608, 1.65),
    (-4.4038, 0.1092, None),
    (-2.2473, 0.2, 1.55),
    (-7.9696, 0.9666, None),  # 10
    (-3.5901, 0.7552, 1.55),
    (-7.7945, 0.2735, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4165, None),  # 14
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
