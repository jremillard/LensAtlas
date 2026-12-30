"""Wide angle projection television lens, 74.81 mm F/0.98, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 773.2231  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1857e-06, -5.9949e-10, 7.3505e-14, 2.8521e-17, 3.7614e-21, 2.3315e-24),
    2: (0.0, -2.107e-07, 4.0899e-10, -6.8147e-13, 1.093e-15, -6.9553e-19, 1.6389e-22),
    3: (0.0, 1.5162e-06, 3.8946e-11, -2.4176e-13, -1.7906e-17, -5.2558e-21, -3.1562e-25),
    4: (0.0, 1.2987e-06, -5.2083e-10, 4.817e-14, -3.6589e-17, -6.7738e-21, 8.8584e-24),
    7: (0.0, 1.5559e-06, 3.0835e-10, -3.9575e-13, 3.3409e-16, 1.7969e-19, -2.0574e-22),
    8: (0.0, 1.0035e-06, 3.6892e-10, -3.4405e-13, 8.6351e-17, 1.9554e-19, 1.8083e-22),
    9: (0.0, -7.2694e-07, -4.3263e-09, 1.0695e-11, -1.5654e-14, 1.1131e-17, -2.5901e-21),
    10: (0.0, -5.2954e-07, 1.3193e-09, -4.7572e-12, 8.8568e-15, -7.8968e-18, 3.2523e-21),
    11: (0.0, -6.361e-06, 1.5988e-08, -3.1292e-11, 3.26e-14, -1.7221e-17, 3.3709e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (82.1238, 8.0, 1.49354),  # 1
    (150.1071, 11.73334, None),
    (-120.5126, 8.0, 1.49354),
    (-117.3231, 1.0, None),
    (69.0, 27.0, 1.59142),  # 5
    (-145.4355, 1.0, None),
    (-637.2584, 4.5, 1.49354),
    (512.7397, 8.21973, None),
    (-1560.8311, 7.0, 1.49354),
    (-104.4605, 25.28039, None),  # 10
    (-41.8838, 4.0, 1.49354),
    (-42.7, 9.0, 1.443),
    (0.0, 14.6, 1.566),
    (-350.0, 0.0, None),  # 14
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
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
