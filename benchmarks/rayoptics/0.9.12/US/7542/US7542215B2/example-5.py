"""Zoom lens, 5 elements, 5.6 to 16 mm, f/2.69 to 4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (15.17873, 6.46181, 2.06797),
    2: (6.04837, 9.21966, 2.067769),
    3: (0.72232, 13.81607, 2.067366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7293, 0.000301792, 5.54304e-07, 1.26526e-07, -1.36967e-09),
    6: (-100.0, 0.00152083, 9.20001e-07, -2.74051e-06, -8.7885e-08),
    10: (-2.0035, -0.000498255, -1.32297e-05, 1.23281e-05, 8.52919e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (39.6857, 1.05, 1.85135),  # 1
        (5.0888, 1.6578, None),
        (7.9288, 1.65, 1.84666),
        (16.7722, d4, None),
        (4.8421, 1.8, 1.6935),  # 5
        (234.7727, 0.108, None),
        (34.6361, 1.7014, 1.84666),
        (5.2926, 0.5, None),
        (-301.0653, 1.0, 1.6935),
        (-7.7243, d10, None),  # 10
        (0.0, 0.76, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
