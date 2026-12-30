"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d31
    1: (2.1, 20.59, 2.71, 12.09, 38.001024),
    2: (25.6, 8.89, 10.13, 4.67, 54.31016),
    3: (49.66, 2.5, 13.8, 1.0, 67.964235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.151e-05, -2.4512e-08, 2.7675e-11, 1.3077e-13),
    29: (0.0, 1.2549e-05, 3.1756e-08, -1.5401e-10, 6.7304e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (212.4279, 2.0, 1.801),  # 1
        (52.1789, 8.3, 1.48749),
        (-424.8582, 0.1, None),
        (55.4289, 5.5, 1.6968),
        (563.3093, d5, None),  # 5
        (94.6395, 0.15, 1.55389),
        (74.8101, 1.2, 1.7725),
        (13.6287, 6.5, None),
        (-36.1189, 1.0, 1.79952),
        (42.8459, 0.1, None),  # 10
        (28.7346, 4.8, 1.84666),
        (-32.5961, 0.8, None),
        (-22.0137, 1.0, 1.7859),
        (-176.4859, d14, None),
        (72.9747, 2.7, 1.62041),  # 15
        (-29.6905, 0.1, None),
        (24.719, 3.6, 1.48749),
        (-30.6554, 1.0, 1.84666),
        (-1410.7071, d19, None),
        (-33.1023, 1.0, 1.7725),  # 20
        (24.9298, 0.07, None),
        (25.2016, 2.3, 1.80518),
        (175.5103, d23, None),
        (74.5356, 5.1, 1.49782),
        (-22.6485, 0.1, None),  # 25
        (74.8572, 4.6, 1.49782),
        (-28.0702, 1.0, 1.7725),
        (-34.9408, 0.05, 1.55389),
        (-33.2769, 1.0, None),
        (-28.9921, 1.2, 1.801),  # 30
        (-120.4819, d31, None),  # 31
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
