"""Miniature camera lens, 7 elements, 3.88 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-11.229, -0.076891, 0.0044942, 0.035079, -0.032541, -0.0099754, 0.010484, 0.0052202),
    2: (-4.6317, -0.05872, -0.0068187, 0.029411, -0.0093767, -0.020834, -0.0057081, 0.0072553),
    3: (0.14447, -0.1472, 0.064701, -0.0024967, -0.010725, 0.0042085, -0.006673, -0.004459),
    4: (-895.0, -0.10035, 0.049596, 0.011553, 0.0028269, -0.017718, -0.0056883, 0.0054495),
    5: (48.755, -0.0090269, 0.010043, -0.0046182, -0.0095159, -0.011441, -0.0058284, 0.0012163),
    6: (0.0, 0.013386, 0.018743, -0.021234, -0.0067061, -0.0019079, -0.0013354, 0.00085237),
    7: (0.25124, -0.12002, 0.035602, -0.017253, 0.0035576, -0.0019873, 0.0014226, -0.0010372),
    8: (0.46384, -0.077918, -0.0074125, 0.0019707, 0.0038421, -0.0016404, -0.0015935, 0.00029564),
    9: (4.8815, 0.020282, 0.015802, -0.0051985, -0.00051931, -6.9107e-05, 4.3473e-05, -1.3547e-06),
    10: (-3.4045, -0.029406, 0.033358, -0.0047472, -0.00072856, 3.3301e-05, 1.108e-05, 1.3836e-05),
    11: (31.063, -0.01527, 0.002181, 0.00020987, 2.7245e-05, -3.001e-05, 3.9009e-06, -1.4891e-07),
    12: (11.443, -0.011022, -0.003404, 0.00014605, -8.6856e-06, 3.2764e-06, -1.0342e-06, 1.2895e-07),
    13: (-7.3076, -0.032104, -0.0011104, 0.00021023, -2.8802e-06, -3.049e-06, 4.3397e-07, 8.1127e-08),
    14: (-4.3678, -0.041266, 0.0057432, -0.0003778, -2.1498e-06, 1.3632e-06, 3.4094e-08, -4.9676e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.986, 0.24, 1.6355),  # 1
    (1.427, 0.04, None),
    (1.879, 0.575, 1.5352),
    (14.736, 0.04, None),
    (10.705, 0.418, 1.5352),  # 5
    (-10.214, 0.085, None),
    (1.744, 0.324, 1.6355),
    (2.002, 1.252, None),
    (-3.796, 0.518, 1.5352),
    (-1.292, 0.03, None),  # 10
    (14.645, 0.747, 1.8014),
    (8.823, 0.09, None),
    (2.75, 0.32, 2.0018),
    (1.378, 0.463, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
