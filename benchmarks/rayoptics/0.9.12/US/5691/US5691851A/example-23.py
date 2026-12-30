"""Zoom lens, 12 elements, 28.8 to 101.96 mm, f/4.3 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d16, d22
    1: (11.17, 1.0, 1.62, 6.51, 7.059794),
    2: (7.84, 4.57, 1.28, 2.36, 24.016122),
    3: (0.92, 7.36, 0.71, 0.71, 50.202517),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (4.91, -0.00012, -6.48e-07, -1.53e-08),
    15: (1.19, 2.27e-05, 1.48e-07, 1.04e-09),
}  # fmt: skip


def rows(d5, d9, d14, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-4116.96, 2.6, 1.51741),  # 1
        (-51.61, 0.88, None),
        (-32.32, 1.2, 1.77249),
        (28.95, 2.8, 1.84665),
        (265.48, d5, None),  # 5
        (18.85, 1.0, 1.84665),
        (13.87, 4.0, 1.48749),
        (-21.28, 1.0, 1.84665),
        (-27.55, d9, None),
        (0.0, 3.0, None),  # 10
        (-25.23, 1.36, 1.80518),
        (-47.39, 0.14, None),
        (-36.1, 6.85, 1.6779),
        (-12.22, d14, None),
        (-19.48, 2.5, 1.58312),  # 15
        (-16.04, d16, None),
        (-32.4, 3.0, 1.76181),
        (-18.03, 0.17, None),
        (-25.42, 1.3, 1.69679),
        (-921.97, 4.59, None),  # 20
        (-14.26, 1.5, 1.71299),
        (190.18, d22, None),  # 22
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
