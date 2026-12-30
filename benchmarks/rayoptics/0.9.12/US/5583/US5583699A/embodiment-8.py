"""Zoom lens, 12 elements, 1 to 11.4 mm, f/1.65 to 1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d18, d23, d25
    1: (0.21, 5.81, 1.61, 1.02, 0.8551451),
    2: (3.43, 2.59, 0.9, 1.71, 0.8623227),
    3: (5.58, 0.45, 1.31, 1.31, 0.8485421),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -0.00252796, 0.000298987, 0.000475191, -0.000159625),
}  # fmt: skip


def rows(d7, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (23.1696, 0.3061, 1.84666),  # 1
        (7.7976, 0.9628, 1.51633),
        (23.2595, 0.0408, None),
        (13.4142, 0.838, 1.72),
        (-61.4809, 0.0408, None),  # 5
        (5.8666, 0.7968, 1.72),
        (14.596, d7, None),
        (12.2119, 0.1633, 1.7725),
        (1.5441, 0.7873, None),
        (-3.5821, 0.1429, 1.6968),  # 10
        (3.5821, 0.2724, None),
        (3.6512, 0.4921, 1.84666),
        (71.9571, d13, None),
        (0.0, 0.2449, None),
        (3.3555, 0.6246, 1.58313),  # 15
        (-8.2938, 0.237, None),
        (-2.4818, 0.2041, 1.59551),
        (-2.9772, d18, None),
        (4.9603, 0.1633, 1.78472),
        (1.7557, 0.5777, 1.51633),  # 20
        (-12.4206, 0.0306, None),
        (3.9947, 0.3996, 1.51633),
        (-12.9695, d23, None),
        (0.0, 1.0204, 1.51633),
        (0.0, d25, None),  # 25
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
