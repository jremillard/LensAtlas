"""Zoom lens, 6 elements, 29 to 56 mm, f/3.62 to 6.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (18.0, 12.829, 9.650771),
    2: (11.696, 7.834, 21.100931),
    3: (1.653, 4.911, 33.577804),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (0.0, 0.0, -0.00034056, 0.0, -1.9147e-06, 0.0, -9.0488e-09, 0.0, -2.8594e-11, 0.0, 0.0),
    6: (0.0, 0.0, -0.00029546, 0.0, -1.5539e-06, 0.0, 1.2951e-08, 0.0, 1.153e-10, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 2.8487e-05, -2.3841e-06, -2.764e-07, -5.0073e-08, 2.6638e-08, -2.3884e-09, 5.4324e-12, -1.4502e-12, 7.8652e-13),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-388.291, 1.0, 1.52584),  # 1
        (22.872, 0.5, None),
        (24.528, 3.5, 1.805),
        (41.358, d4, None),
        (19.296, 2.45, 1.7985),  # 5
        (13.855, 3.0, None),
        (39.306, 3.8, 1.51728),
        (-11.637, d8, None),
        (-65.28, 3.35, 1.5251),
        (-23.492, 4.45, None),  # 10
        (-12.977, 1.0, 1.63854),
        (1784.089, d12, None),  # 12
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
