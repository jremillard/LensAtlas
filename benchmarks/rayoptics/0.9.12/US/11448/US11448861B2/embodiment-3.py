"""Zoom lens, 7 elements, 35.33 to 12.89 mm, f/4.19 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.65  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (0.03, 0.02, 17.55),
    2: (5.74, 0.07, 8.48),
    3: (13.11, 0.0, 4.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    7: (0.0, 4.9893e-05, -4.5445e-05, 3.8446e-05, -1.193e-05, 2.2894e-06, -2.7422e-07, 1.995e-08, -8.0674e-10, 1.3912e-11),
    8: (0.0, 0.00040672, -4.6538e-05, 4.5668e-05, -1.4694e-05, 2.926e-06, -3.6195e-07, 2.7067e-08, -1.1185e-09, 1.9572e-11),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (8.2831, 3.3927, 1.91),  # 1
        (8.7411, 1.0372, None),
        (-180.7267, 0.25, 1.65),
        (8.6366, d4, None),
        (8.532, 1.016, 1.74),  # 5
        (-66.0563, 0.03, None),
        (22.6594, 0.5, 1.67),
        (24.3013, d8, None),
        (8.1849, 0.7322, 1.5),
        (33.6591, 0.0, None),  # 10
        (33.6591, 1.1795, 1.93),
        (7.861, d12, None),
        (7.3827, 1.2294, 1.93),
        (8.1383, 7.5282, None),
        (0.0, 0.21, 1.52),  # 15
        (0.0, 0.29, None),  # 16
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
