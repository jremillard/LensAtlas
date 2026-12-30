"""Miniature camera lens, 7 elements, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.194, 0.011853, -0.053087, 0.24004, -0.52949, 0.62685, -0.38896, 0.085395),
    2: (3.3566, -0.64586, 0.79485, -0.19552, -1.0558, 1.3039, -0.51789, 0.00096976),
    3: (-1.1811, -0.56835, 0.24314, 2.3632, -6.3839, 7.6783, -4.5447, 1.091),
    4: (3.8882, -0.16904, -0.33589, 2.2023, -4.8885, 5.3484, -2.8668, 0.60682),
    5: (-25.502, -0.045597, -0.21608, 1.1604, -4.8515, 10.232, -11.482, 5.365),
    6: (-99.0, -0.12977, 0.037882, 0.18025, -0.97659, 1.1737, -0.80228, 0.36666),
    7: (-49.623, -0.38341, 0.36072, -1.3025, 3.7589, -5.7181, 4.4508, -1.3918),
    8: (99.0, -0.38646, -0.066475, 0.29111, 0.33436, -0.58527, 0.26479, -0.038525),
    9: (-5.4811, -0.16975, 0.40897, -0.33002, 0.15623, -0.076386, 0.036077, -0.0075623),
    10: (-2.1552, -0.21601, 1.0989, -1.7548, 1.4592, -0.67479, 0.16453, -0.016524),
    11: (-63.912, 0.18413, -0.24296, -0.011694, 0.16278, -0.13134, 0.044813, -0.0055844),
    12: (-99.0, 0.30394, -0.42536, 0.25684, -0.093967, 0.020182, -0.0022258, 9.5463e-05),
    13: (23.215, -0.1767, 0.0052289, 0.056366, -0.026661, 0.0055555, -0.00056533, 2.276e-05),
    14: (-11.338, -0.1608, 0.058578, -0.0067405, -0.0024368, 0.00087417, -9.5342e-05, 3.2664e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.39, 0.616, 1.5439),  # 1
    (2.206, 0.04, None),
    (1.805, 0.225, 1.6607),
    (2.024, 0.305, None),
    (22.569, 0.298, 1.5439),  # 5
    (443.55, 0.151, None),
    (12.009, 0.27, 1.7002),
    (54.589, 0.151, None),
    (-1.451, 0.26, 1.7002),
    (-1.899, 0.04, None),  # 10
    (2.725, 0.42, 1.5439),
    (-3.863, 0.28, None),
    (-15.617, 0.262, 1.5348),
    (1.412, 0.42, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.337, None),  # 16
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
