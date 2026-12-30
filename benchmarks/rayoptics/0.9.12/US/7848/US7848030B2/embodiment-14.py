"""Zoom lens, 9 elements, 6.1 to 17.993 mm, f/3.06 to 3.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d10, d11, d14, d17, d21
    1: (13.91, 0.46, 1.34, 6.23, 5.33, 1.36),
    2: (3.96, 12.72, 2.96, 4.96, 2.26, 1.36),
    3: (0.51, 14.27, 8.18, 3.09, 1.09, 1.36),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 1.59251e-05, 4.32015e-07),
    8: (0.0, -3.16339e-05, -1.13143e-07),
    15: (0.0, -0.000725293, -2.99773e-05),
    17: (0.0, -0.000143049, -5.80127e-06),
}  # fmt: skip


def rows(d7, d10, d11, d14, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.073, 0.9, 1.74738),  # 1
        (9.328, 3.67, None),
        (0.0, 10.0, 1.88),
        (0.0, 0.72, None),
        (-55.494, 2.2, 1.8061),  # 5
        (-11.72, 5.54, 1.51633),
        (30.291, d7, None),
        (16.684, 6.34, 1.69397),
        (-12.0, 0.9, 1.84465),
        (-25.607, d10, None),  # 10
        (0.0, d11, None),
        (-19.599, 0.9, 1.52152),
        (6.828, 1.49, 1.81464),
        (17.305, d14, None),
        (25.754, 5.67, 1.56907),  # 15
        (-6.2, 0.35, 1.65228),
        (-8.121, d17, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.6, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
