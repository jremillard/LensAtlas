"""Zoom lens, 12 elements, 29.1 to 114.997 mm, f/4.46 to 15.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d22
    1: (2.0, 1.1371, 9.016, 7.799525),
    2: (8.8087, 1.645, 4.0613, 35.650216),
    3: (10.8378, 0.77, 2.2023, 73.666302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.3688e-05, 3.6198e-09, 3.2152e-09, -3.6846e-11),
    6: (0.0, -1.0954e-05, 7.1218e-09, 2.4759e-09, -2.8532e-11),
    14: (0.0, -8.1462e-05, -2.25e-06, -1.877e-08, 4.8543e-10),
    17: (0.0, 0.00027459, 3.6486e-06, 2.844e-08, 2.0101e-09),
    18: (0.0, 0.00021043, 1.4156e-06, -1.5481e-08, -1.0481e-10),
    21: (0.0, -3.7836e-05, -3.0347e-07, -5.0482e-09, 1.1249e-10),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-60.9583, 1.55, 1.497),  # 1
        (-30.6163, 0.1, None),
        (-35.9542, 0.65, 1.81835),
        (26.1973, 1.55, 1.80518),
        (163.2541, 0.1, None),  # 5
        (14.4671, 1.7712, 1.788),
        (34.3824, d7, None),
        (-14.9121, 1.0, 1.801),
        (11.5354, 0.2937, None),
        (14.1635, 1.8252, 1.7847),  # 10
        (-22.0243, 0.8841, None),
        (0.0, d12, None),
        (10.7374, 2.1563, 1.48749),
        (-56.1446, 1.5243, None),
        (-198.3484, 1.0, 1.80518),  # 15
        (11.1282, 2.6888, 1.58267),
        (-14.8104, d17, None),
        (-10.72, 1.0, 1.6968),
        (-20.6408, 3.2243, 1.84666),
        (-11.8992, 0.229, None),  # 20
        (-12.6565, 1.2, 1.741),
        (110.686, d22, None),  # 22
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
