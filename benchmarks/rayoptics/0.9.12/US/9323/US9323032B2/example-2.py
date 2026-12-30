"""Projection zoom lens, 8 elements, 1 to 1.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d14, d16
    1: (0.13, 0.217, 0.6199971),
    2: (0.705, 0.123, 0.6206311),
    3: (0.955, 0.076, 0.6209506),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (111.402, 0.0188927, 0.56932, -2.09058, 6.46864, -11.2223, 11.2813, -6.41505, 9.70374, -47.8172, 119.694, -162.133, 128.954, -59.802, 13.2244),
    2: (68.6906, 0.0276414, 0.299983, 0.388689, -6.01231, 22.4306, -37.0535, 43.9392, -104.852, 199.845, -123.162, -84.6265, 98.4647, 24.7129, -34.1456),
    10: (0.04263, 0.0, 0.0927842, -0.575406, 2.52726, 4.88381, -34.9419, 44.0189, 21.0206, 12.3745, -209.532, 69.3309, 408.009, -448.698, 130.586),
    11: (0.62814, 0.0, 0.226427, 0.20426, -0.746872, 6.63793, -15.395, 13.7807, 14.3915, -134.207, 381.305, -299.59, -470.429, 919.223, -416.333),
}  # fmt: skip


def rows(d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-11.562, 0.279, 1.491),  # 1
        (-6.916, 0.25, None),
        (-1.773, 0.063, 1.5317),
        (0.98, 1.134, None),
        (2.519, 0.222, 1.7234),  # 5
        (-4.414, 1.848, None),
        (-353.146, 0.284, 1.6031),
        (-0.963, 0.081, 1.8467),
        (-1.982, d9, None),
        (-1.714, 0.152, 1.491),  # 10
        (-1.468, 0.131, None),
        (-2.178, 0.201, 1.5673),
        (1.505, 0.604, 1.6968),
        (-1.435, d14, None),
        (0.0, 1.334, 1.5163),  # 15
        (0.0, d16, None),  # 16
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
