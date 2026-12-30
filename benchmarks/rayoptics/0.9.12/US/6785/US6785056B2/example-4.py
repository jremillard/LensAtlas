"""Zoom lens, 7 elements, 4.52161 to 12.89602 mm, f/2.5234 to 4.5401. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.08487, 2.0, 1.2),
    2: (4.78144, 8.61349, 0.6),
    3: (1.5, 14.24568, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00066705, 1.8556e-05, -5.2741e-07),
    6: (0.0, -0.00056147, 1.958e-05, -2.9306e-06),
    13: (0.0, -0.00097948, 4.3215e-05, -2.2531e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-90.526, 0.7, 1.6935),  # 1
        (6.9963, 2.4, None),
        (15.5562, 1.6, 1.84666),
        (35.457, d4, None),
        (0.0, 1.2, None),  # 5
        (6.8717, 1.7, 1.8061),
        (-32.7562, 0.2, None),
        (10.9848, 1.5, 1.7725),
        (-57.7545, 0.6, 1.84666),
        (4.8088, d10, None),  # 10
        (-23.4086, 1.5, 1.48749),
        (-9.0966, d12, None),
        (9.0801, 1.5, 1.58913),
        (50.0, 0.5, None),
        (0.0, 1.6, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2048, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
