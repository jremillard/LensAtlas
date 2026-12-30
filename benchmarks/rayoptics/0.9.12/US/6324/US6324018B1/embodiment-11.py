"""Zoom lens, 17 elements, 28.979 to 290.373 mm, f/4.88 to 7.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d32
    1: (0.901, 23.449, 21.049, 39.538064),
    2: (20.727, 9.723, 7.559, 89.10617),
    3: (37.912, 1.3, 0.9, 180.951035),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -1.1729e-05, 6.7005e-10, -2.5767e-11, 9.7483e-14),
}  # fmt: skip


def rows(d5, d14, d21, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (103.707, 2.8, 1.84666),  # 1
        (61.129, 8.293, 1.48749),
        (-309.247, 0.1, None),
        (44.186, 6.0, 1.48749),
        (155.661, d5, None),  # 5
        (206.631, 1.6, 1.7725),
        (17.847, 5.1, None),
        (-50.115, 1.3, 1.7725),
        (45.347, 0.1, None),
        (33.258, 4.65, 1.80518),  # 10
        (-23.529, 1.0, 1.788),
        (-93.424, 1.055, None),
        (-33.938, 1.2, 1.804),
        (-389.312, d14, None),
        (0.0, 0.65, None),  # 15
        (60.767, 4.0, 1.497),
        (-43.384, 0.12, None),
        (37.872, 3.8, 1.48749),
        (-128.796, 4.367, None),
        (-41.712, 1.25, 1.84666),  # 20
        (-355.342, d21, None),
        (102.938, 4.7, 1.48749),
        (-50.0, 1.2, 1.57501),
        (-57.088, 3.36, None),
        (-68.395, 1.65, 1.7725),  # 25
        (-354.201, 1.2, None),
        (50.61, 3.7, 1.51823),
        (-868.113, 0.15, None),
        (43.388, 5.0, 1.54814),
        (-107.625, 5.223, None),  # 30
        (-218.644, 1.5, 1.83481),
        (45.449, d32, None),  # 32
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
