"""Projection lens, 15 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.0017239, 0.0021611, -0.0001935, -5.4588e-05, 1.2204e-05, -6.1808e-07, -4.0878e-08, 4.4501e-09, -2.694e-11, -4.7943e-12),
    2: (-3.7978, 0.0020817, 0.0017208, -0.00030475, 1.5836e-05, 6.6304e-08, -4.5356e-07, 6.424e-08, 2.1858e-09, -7.6997e-10, 3.2688e-11),
    19: (0.0, 0.0, 0.0031361, -0.0015439, 0.00040962, 0.00054306, -0.00047113, 0.00012148, -9.0366e-06, 0.0, 0.0),
    20: (0.0, 0.0, 0.0046555, -0.0035912, 0.003592, -0.0016411, 0.00023972, 4.1977e-05, -1.3267e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.4162, 1.7034, 1.491),  # 1
    (37.9557, 1.095, None),
    (24.1854, 0.6814, 1.75),
    (7.1878, 2.6547, None),
    (26.3292, 0.5354, 1.75),  # 5
    (5.7731, 3.4424, None),
    (-11.2714, 0.438, 1.59292),
    (7.8123, 5.0928, 1.70127),
    (-6.4037, 0.3772, 1.80001),
    (-15.7842, 16.1215, None),  # 10
    (0.0, 2.6768, None),
    (0.0, 2.8609, None),
    (-4.1437, 0.292, 1.68901),
    (-5.1274, 0.073, None),
    (4.6287, 1.7266, 1.61521),  # 15
    (-4.3454, 0.2433, 1.804),
    (4.3454, 1.7781, 1.497),
    (-4.3697, 0.073, None),
    (-8.6698, 0.657, 1.51007),
    (-14.9828, 0.073, None),  # 20
    (10.9545, 1.7243, 1.49521),
    (-3.4274, 0.2433, 1.79999),
    (4.4042, 1.4761, 1.497),
    (-16.7293, 0.073, None),
    (9.6024, 1.798, 1.497),  # 25
    (-5.3697, 6.5946, None),
    (0.0, 0.2555, 1.5168),
    (0.0, 0.006113275, None),  # 28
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
