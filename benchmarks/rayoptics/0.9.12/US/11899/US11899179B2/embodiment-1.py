"""Wide-angle lens, 6 elements, 4.96 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-68.4083, 0.0017627, -9.0644e-05, 3.5165e-06, -9.0132e-08, 1.4337e-09, -1.2773e-11, 4.858e-14),
    2: (-0.9946, 0.0081412, -0.0019946, 0.00064585, -0.00013181, 1.6069e-05, -1.0205e-06, 2.5169e-08),
    3: (0.6968, 0.00176, -0.00046687, 0.0009466, -0.0004517, 0.00012086, -1.6698e-05, 8.5005e-07),
    4: (-0.1843, 0.011632, 0.0024285, -0.0008859, 0.00079161, -0.0002739, 4.9264e-05, -4.1661e-06),
    5: (18.4619, 0.0019177, 0.0049773, -0.0079627, 0.0081292, -0.0046122, 0.0013696, -0.00016596),
    6: (-0.2363, -0.010095, 0.0041763, -0.00076622, -2.6665e-06, 3.1182e-05, -5.249e-06, 2.9934e-07),
    7: (3.1684, -0.010993, 0.0040573, -0.00086088, 0.00011678, -9.7971e-06, 4.6345e-07, -9.4976e-09),
    8: (-0.6887, -0.0092625, 0.0010127, 0.00036924, -0.00012373, 1.5009e-05, -8.4477e-07, 1.8419e-08),
    9: (-8.9311, -0.0036922, -0.00029472, 0.00040947, -0.00011635, 1.3627e-05, -7.6133e-07, 1.7037e-08),
    10: (7.7527, -0.0026639, 0.00084083, -0.00016759, 1.6617e-05, -9.0559e-07, 2.6091e-08, -3.1352e-10),
    11: (-0.6588, -0.014028, 0.0012744, -9.8329e-05, 5.1154e-06, -1.5882e-07, 2.6266e-09, -1.7766e-11),
    12: (-0.547, -0.0069456, 0.00036444, -1.6159e-05, 4.455e-07, -8.0331e-09, 9.7327e-11, -6.4787e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.6561, 1.502, 1.54),  # 1
    (4.1606, 1.6604, None),
    (4.6336, 0.9265, 1.65),
    (6.3178, 1.0815, None),
    (15.148, 2.5226, 1.55),  # 5
    (-5.5787, 0.3109, None),
    (12.8553, 2.65, 1.6),
    (-5.501, 0.05, None),
    (-7.8586, 0.9465, 1.67),
    (14.0723, 0.9809, None),  # 10
    (4.5729, 2.816, 1.54),
    (5.886, 1.4705, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.37, None),  # 14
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
