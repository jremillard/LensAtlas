"""Zoom lens, 8 elements, 29.2 to 48.6 mm, f/3.6 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (6.15, 5.96, 10.33807),
    2: (2.07, 3.97, 18.50577),
    3: (1.27, 2.32, 25.2931),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 4.818e-05, -1.422e-05, -2.838e-05, 6.144e-07, -2.69e-07, -9.503e-09, 1.64e-09, 1.056e-10, -1.997e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -0.05658, 5.65e-05, -0.0002415, 5.273e-06, 1.226e-07, -3.693e-07, -1.517e-08, 7.281e-09, -5.988e-10, 0.0, 4.509e-12, 0.0, -1.168e-13, 0.0, 2.784e-16),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-117.68, 1.4, 1.72),  # 1
        (20.47, 0.29, None),
        (13.95, 2.26, 1.68893),
        (19.99, d4, None),
        (24.28, 3.49, 1.57135),  # 5
        (-38.33, 0.18, None),
        (10.79, 2.5, 1.57135),
        (39.73, 0.73, None),
        (-33.36, 3.1, 1.84666),
        (12.05, 0.3, None),  # 10
        (18.24, 2.85, 1.68893),
        (-16.49, 1.01, None),
        (0.0, d13, None),
        (-17.28, 2.77, 1.68893),
        (-10.09, 2.4, None),  # 15
        (-41.95, 1.07, 1.66672),
        (-36.5, d17, None),  # 17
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
                coefs=[0.0, *terms],  # starts with r^1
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
