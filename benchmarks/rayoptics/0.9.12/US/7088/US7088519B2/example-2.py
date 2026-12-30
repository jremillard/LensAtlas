"""Zoom lens, 7 elements, 5.14 to 15.71 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (13.84, 4.1, 0.84, 0.4115972),
    2: (2.57, 15.5, 0.84, 0.4192667),
    3: (12.55, 4.62, 0.83, 0.4123989),
    4: (2.11, 16.93, 0.87, 0.3859052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8403, 0.00036335, 3.9894e-06, 2.2275e-08, -2.4942e-09),
    7: (-22.1166, 0.00013291, 6.9879e-06, 8.9201e-08, 3.6495e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (81.1456, 1.3, 1.8061),  # 1
        (4.4868, 1.3, None),
        (7.3521, 2.2, 1.84666),
        (21.5379, d4, None),
        (0.0, 0.4, None),  # 5
        (8.0088, 1.5, 1.58313),
        (-22.6102, 0.2, None),
        (5.2078, 1.6, 1.744),
        (18.647, 0.8, 1.84666),
        (3.6276, 0.8, None),  # 10
        (-17.54, 1.0, 1.834),
        (-13.4024, d12, None),
        (14.6125, 2.2, 1.755),
        (-37.0829, d14, None),
        (0.0, 2.26, 1.54437),  # 15
        (0.0, 0.71, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
