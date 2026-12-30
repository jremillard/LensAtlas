"""Zoom lens, 18 elements, 10.5 to 21 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.52  # no value depends on it

POSITIONS = {  # d12, d17, d20
    1: (16.97, 1.17, 18.4),
    2: (10.07, 14.83, 11.64),
    3: (6.06, 28.49, 1.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.06357e-06, -7.33504e-09, 9.49818e-12, -6.69349e-15, 2.48987e-18),
    16: (0.0, -1.73308e-05, 3.37473e-08, -2.63337e-10, 9.40008e-13, -9.53132e-16),
    17: (0.0, -1.03271e-05, 4.81257e-08, -3.14294e-10, 1.21513e-12, -1.47785e-15),
}  # fmt: skip


def rows(d12, d17, d20):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (98.81978, 2.565, 1.772499),  # 1
        (24.49801, 14.92817, None),
        (53.43399, 1.71, 1.696797),
        (19.10829, 13.55157, None),
        (-52.94064, 1.71, 1.696797),  # 5
        (37.8524, 0.19983, None),
        (34.7256, 4.5258, 1.85478),
        (107.9196, 1.94919, None),
        (55.04475, 6.2776, 1.48749),
        (-54.00646, 0.19202, None),  # 10
        (-635.45495, 1.71, 1.834),
        (61.63147, d12, None),
        (32.18839, 10.47861, 1.48749),
        (-30.04932, 1.2, 1.84666),
        (-45.19363, 0.2, None),  # 15
        (113.36465, 4.94151, 1.583126),
        (-71.25404, d17, None),
        (-66.26307, 1.0, 1.882997),
        (21.28891, 3.42625, 1.808095),
        (104.96393, d20, None),  # 20
        (0.0, 3.00972, None),
        (23.82123, 3.99006, 1.58913),
        (-148.75008, 0.61888, None),
        (-55.41955, 1.0, 2.00069),
        (25.04187, 4.31536, 1.92286),  # 25
        (-45.94351, 0.2, None),
        (-59.27785, 1.0, 1.800999),
        (23.9416, 5.46854, 1.496999),
        (-25.17361, 3.75678, None),
        (56.21741, 4.98165, 1.496999),  # 30
        (-18.16856, 1.0, 1.85478),
        (-54.44478, 41.28, None),  # 32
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
