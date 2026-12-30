"""Zoom lens, 16 elements, 16.5 to 131 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d14, d19, d22, d28
    1: (1.91, 21.5, 1.1, 20.67, 37.993181),
    2: (23.15, 7.15, 14.83, 6.94, 52.827253),
    3: (49.57, 1.5, 20.21, 1.57, 60.308454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.0584e-05, -5.7658e-08, -1.8724e-10, 1.1512e-12),
}  # fmt: skip


def rows(d5, d14, d19, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (126.5546, 2.0, 1.84666),  # 1
        (66.7784, 7.0, 1.64),
        (1067.8052, 0.1, None),
        (60.0769, 5.0, 1.62041),
        (207.1273, d5, None),  # 5
        (-4378.6441, 0.05, 1.55389),
        (166.176, 1.2, 1.804),
        (13.5653, 5.4, None),
        (-33.1216, 0.9, 1.804),
        (45.4545, 0.1, None),  # 10
        (30.7925, 4.5, 1.80518),
        (-26.3806, 0.36, None),
        (-21.6727, 0.8, 1.804),
        (-75.617, d14, None),
        (71.3254, 2.8, 1.5168),  # 15
        (-42.6068, 0.1, None),
        (31.1567, 3.2, 1.5168),
        (-16.7666, 0.8, 1.80518),
        (-36.0879, d19, None),
        (-58.5031, 2.6, 1.84666),  # 20
        (-23.4581, 0.8, 1.804),
        (60.6686, d22, None),
        (297.9151, 4.3, 1.58913),
        (-24.0171, 0.1, None),
        (61.494, 3.8, 1.5168),  # 25
        (-44.8361, 1.32, None),
        (-25.4443, 1.1, 1.80518),
        (-77.7656, d28, None),  # 28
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
