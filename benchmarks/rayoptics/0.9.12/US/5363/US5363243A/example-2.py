"""Zoom lens, 8 elements, 29 to 77.3 mm, f/3.6 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (3.79, 10.63, 8.1),
    2: (6.98, 5.15, 27.19),
    3: (9.74, 2.35, 51.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.0328626e-05, -3.0242012e-07, 1.4154205e-09),
    9: (0.0, 7.6751422e-05, 9.2777629e-08, 1.4241736e-09),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-36.99, 1.5, 1.804),  # 1
        (-202.084, 3.6, None),
        (165.024, 3.8, 1.6968),
        (-31.924, d4, None),
        (-19.914, 3.49, 1.804),  # 5
        (-207.063, 2.84, None),
        (16.82, 2.3, 1.80518),
        (11.942, 6.67, 1.58913),
        (-16.085, d9, None),
        (-34.131, 2.78, 1.80518),  # 10
        (-18.175, 0.1, None),
        (-54.094, 1.3, 1.7725),
        (1968.945, 3.61, None),
        (-13.182, 1.4, 1.83481),
        (-185.635, d15, None),  # 15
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
