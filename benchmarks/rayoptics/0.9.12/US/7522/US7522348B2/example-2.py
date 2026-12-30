"""Zoom projection lens, 11 elements, 0.996 to 1.196 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d19, d23
    1: (1.053, 0.865, 0.037, 0.235, -0.008480993),
    2: (0.922, 0.81, 0.193, 0.265, -0.0106485),
    3: (0.802, 0.748, 0.367, 0.273, -0.01291768),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-3.7088768, 1.4443614, -5.1486611, 4.8952889, -1.3587737, 8.6326766, -19.324393, 9.5706145, 6.1221299, -2.1023394, -6.6090427, 3.8918095),
    4: (-2.0633418, 1.4583878, -7.1311892, 13.153565, -11.532876, 2.7807564, 3.4181175, -0.05573676, -4.3143887, -1.1820246, 4.1130515, -0.42767591),
}  # fmt: skip


def rows(d4, d8, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (4.71, 0.095, 1.56384),  # 1
        (1.039, 0.115, None),
        (0.547, 0.121, 1.53159),
        (0.388, d4, None),
        (5.45, 0.217, 1.834),  # 5
        (-2.867, 0.011, None),
        (1.627, 0.134, 1.7725),
        (2.232, d8, None),
        (3.87, 0.053, 1.69895),
        (1.213, 0.041, None),  # 10
        (1.121, 0.235, 1.48749),
        (-1.915, d12, None),
        (1.372, 0.053, 1.62041),
        (0.882, 0.235, None),
        (-0.746, 0.058, 1.834),  # 15
        (2.716, 0.362, 1.497),
        (-0.82, 0.011, None),
        (8.15, 0.232, 1.56384),
        (-2.018, d19, None),
        (2.969, 0.304, 1.62041),  # 20
        (-2.652, 0.468, None),
        (0.0, 1.419, 1.51633),
        (0.0, d23, None),  # 23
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
