"""Miniature camera lens, 7 elements, 6.821 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00094223, -0.00039582, 0.0011292, -0.00095379, 0.00043039, -9.9806e-05, 9.5466e-06, 0.0, 0.0),
    2: (0.0, 0.04481, -0.090681, 0.12562, -0.1177, 0.073667, -0.030115, 0.0076957, -0.0011138, 6.9622e-05),
    3: (0.0, 0.045844, -0.094398, 0.13861, -0.13987, 0.095457, -0.042711, 0.011967, -0.0019011, 0.00013045),
    4: (0.0, 0.018193, -0.030128, 0.061171, -0.08102, 0.071723, -0.040629, 0.01417, -0.0027566, 0.00022799),
    5: (0.0, -0.014138, 0.011628, -0.03281, 0.051237, -0.04841, 0.028662, -0.010368, 0.002117, -0.00018761),
    6: (0.0, -0.019355, 0.010718, -0.022779, 0.028694, -0.022536, 0.011453, -0.0036625, 0.00068926, -5.8503e-05),
    7: (0.0, -0.019369, 0.0017978, -0.0066621, 0.0071283, -0.0060537, 0.0035636, -0.0013196, 0.00027418, -2.3676e-05),
    8: (0.0, -0.0209, 0.0046668, -0.0065382, 0.0041638, -0.0019864, 0.00066244, -0.00014423, 1.8304e-05, -1.0187e-06),
    9: (0.0, -0.04041, 0.021508, -0.0095651, 0.0023194, -0.00021261, -4.9033e-05, 1.7641e-05, -2.1557e-06, 9.9912e-08),
    10: (0.0, -0.073277, 0.031265, -0.010601, 0.0024544, -0.00036755, 3.4261e-05, -1.8647e-06, 5.1451e-08, -4.8396e-10),
    11: (-1.0, -0.031056, 0.0024798, 0.00021627, -0.00032338, 7.1426e-05, -3.9596e-06, -4.5039e-07, 6.2935e-08, -2.087e-09),
    12: (0.0, 0.011379, -0.0092632, 0.0026598, -0.00059169, 8.9872e-05, -8.3959e-06, 4.5317e-07, -1.2767e-08, 1.4176e-10),
    13: (0.0, -0.052761, 0.0087896, -0.00069672, 3.5256e-05, -1.4584e-06, 5.4776e-08, -1.4992e-09, 2.1803e-11, -1.0561e-13),
    14: (-0.4171, -0.054125, 0.011237, -0.0020544, 0.00027619, -2.4863e-05, 1.4308e-06, -5.0327e-08, 9.8503e-10, -8.2268e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.542, 0.943, 1.545),  # 1
    (19.427, 0.04, None),
    (7.743, 0.24, 1.67),
    (3.574, 0.491, None),
    (13.163, 0.294, 1.67),  # 5
    (12.506, 0.312, None),
    (28.826, 0.637, 1.545),
    (-38.117, 0.678, None),
    (8.138, 0.497, 1.5661),
    (4.699, 0.338, None),  # 10
    (3.195, 0.749, 1.545),
    (11.811, 0.945, None),
    (-19.208, 0.629, 1.5346),
    (3.88, 0.305, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.589, None),  # 16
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
