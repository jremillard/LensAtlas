"""Camera lens, 7 elements, 4.0183 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1808, -0.0069706, 0.00043652, -1.632e-05, 3.4132e-07, -3.1525e-09, 3.0514e-12),
    2: (-0.652, -0.01291, 0.00051764, -3.7246e-06, -2.5544e-06, 2.7265e-09, 2.4055e-09),
    8: (-99.0, -0.0016697, 0.00012784, -1.893e-05, 8.4212e-07, -3.7826e-09, -5.1172e-10),
    9: (2.2552, -0.0017364, 0.00017735, -1.6706e-05, 3.6523e-07, -7.035e-09, 1.4336e-10),
    13: (-1.2, -0.0017521, -7.697e-06, -3.0484e-06, -1.701e-07, 1.682e-09, -1.4363e-10),
    14: (0.2328, -0.0019796, 1.3886e-05, -8.1978e-06, 1.257e-07, 1.8044e-09, -2.5365e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.3796, 1.2, 1.59),  # 1
    (1.8553, 3.2873, None),
    (-6.9178, 3.6344, 1.69),
    (-9.6411, 1.3351, None),
    (0.0, 0.1, None),  # 5
    (5.3474, 1.9765, 1.62),
    (-17.2394, 0.8093, None),
    (120.0, 1.0, 1.59),
    (6.8901, 0.1, None),
    (5.8237, 3.2696, 1.5),  # 10
    (-3.4047, 1.0, 1.85),
    (-8.9146, 0.7064, None),
    (5.3848, 1.4554, 1.59),
    (8.0591, 0.4069, None),
    (0.0, 1.05, 1.52),  # 15
    (0.0, 2.6734, None),  # 16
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
