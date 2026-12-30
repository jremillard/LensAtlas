"""Miniature camera lens, 7 elements, 4.345 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.43618, -0.020226, 0.027339, -0.050333, 0.046835, -0.026178, 0.0086182, -0.0013761),
    2: (478.47, -0.057273, 0.094116, -0.097923, 0.063138, -0.023725, 0.0042666, -0.0003726),
    3: (5.495, -0.17018, 0.19528, -0.20753, 0.15422, -0.078692, 0.022998, -0.0032206),
    4: (0.77794, -0.14629, 0.15956, -0.20855, 0.191, -0.11688, 0.039227, -0.0055437),
    5: (19.294, -0.035315, -0.0082359, -0.01748, 0.015155, -0.005879, 0.0016697, -0.00029177),
    6: (25.894, -0.050046, -0.0011944, -0.018658, 0.01376, -0.0065465, 0.0015836, -0.00014353),
    7: (-10.218, -0.044089, 0.0014071, -0.020107, 0.011871, -0.0069394, 0.0016764, 2.6682e-05),
    8: (-11.005, -0.031642, 0.013331, -0.035987, 0.01702, 0.0057292, -0.0068415, 0.0017027),
    9: (-4.1499, 0.011784, 0.011028, -0.068517, 0.07027, -0.028924, 0.0048894, -0.00023073),
    10: (-0.15207, 0.072605, -0.063086, 0.050762, -0.020522, 0.0049676, -0.00079839, 7.6951e-05),
    11: (-10.913, 0.072605, -0.082011, 0.041578, -0.015227, 0.0029218, -0.00020617, -6.0738e-07),
    12: (-11.363, 0.046056, -0.029418, 0.0047911, -0.0002844, -1.553e-05, -7.0407e-07, -4.0586e-08),
    13: (-1.1454, -0.18761, 0.056979, -0.0091284, 0.00075199, -0.00038043, -1.9394e-06, 1.0502e-07),
    14: (-0.80195, -0.17642, 0.059863, -0.017129, 0.0032708, 9.8724e-06, 2.393e-05, -6.1962e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.195, 0.703, 1.5385),  # 1
    (29.565, 0.077, None),
    (3.563, 0.209, 1.6355),
    (2.244, 0.374, None),
    (9.835, 0.323, 1.5449),  # 5
    (10.583, 0.161, None),
    (10.119, 0.375, 1.5449),
    (-6.255, 0.274, None),
    (-1.524, 0.26, 1.6355),
    (-2.055, 0.163, None),  # 10
    (3.156, 0.439, 1.5449),
    (4.125, 0.298, None),
    (2.13, 0.661, 1.5403),
    (1.534, 0.463, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.553, None),  # 16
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
