"""Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.63 to 5.70. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d13, d16, d22, d29
    1: (1.0, 2.7, 21.43, 7.76, 0.41),
    2: (14.23, 2.7, 12.94, 5.22, 11.31),
    3: (29.39, 2.7, 7.85, 3.32, 23.85),
    4: (39.65, 2.7, 3.85, 1.62, 43.03),
    5: (55.71, 2.7, 1.13, 1.2, 43.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-130.0, 4.529e-05, -2.36519e-07, 9.84174e-10, -1.91016e-12),
    23: (-0.858, -2.868e-05, -2.37382e-07, -7.90089e-11, 3.4739e-12),
    24: (0.0, -8.53186e-06, -3.03923e-07, 1.88936e-09, -5.94955e-12),
    29: (0.0, 1.96597e-05, 1.79997e-07, -3.9362e-09, 7.29692e-12),
}  # fmt: skip


def rows(d6, d13, d16, d22, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (90.618, 2.65, 1.85026),  # 1
        (56.548, 0.45, None),
        (58.731, 6.5, 1.497),
        (1683.67, 0.2, None),
        (52.533, 5.2, 1.497),  # 5
        (273.171, d6, None),
        (90.806, 0.08, 1.5194),
        (63.573, 1.4, 1.883),
        (13.049, 6.48, None),
        (-27.461, 1.05, 1.60311),  # 10
        (40.669, 0.2, None),
        (40.595, 4.2, 1.68893),
        (-28.664, d13, None),
        (-19.208, 1.0, 1.6968),
        (19.938, 3.1, 1.801),  # 15
        (-132.991, d16, None),
        (0.0, 1.5, None),
        (28.9, 3.0, 1.497),
        (-83.043, 0.2, None),
        (22.359, 5.45, 1.58267),  # 20
        (-22.265, 1.0, 1.8061),
        (27.235, d22, None),
        (20.229, 4.79, 1.497),
        (-31.055, 0.2, None),
        (-52.455, 1.93, 1.497),  # 25
        (-33.376, 0.2, None),
        (119.322, 1.0, 1.7859),
        (12.871, 4.6, 1.51633),
        (339.93, d29, None),
        (0.0, 4.57, 1.51633),  # 30
        (0.0, 31.02, None),  # 31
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
