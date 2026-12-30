"""Zoom lens, 10 elements, 28.8 to 68 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (36.86, 36.102854),
    2: (15.0, 47.59158),
    3: (1.0, 64.953765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (1.36065, -2.51981e-06, 6.45457e-08, 1.05605e-09, 2.116e-11, -1.68622e-14),
    18: (-1.89215, 2.342e-05, 1.49316e-07, 5.00217e-11, 4.98722e-11, -1.84178e-13),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (59.102, 4.3, 1.61272),  # 1
        (264.644, 0.2, None),
        (110.995, 1.8, 1.834),
        (23.387, 6.6, None),
        (472.72, 1.4, 1.6968),  # 5
        (32.934, 5.0, None),
        (34.607, 4.1, 1.80518),
        (104.307, d8, None),
        (32.633, 3.2, 1.62299),
        (347.297, 2.3, None),  # 10
        (24.68, 3.6, 1.60311),
        (43.893, 0.2, None),
        (20.309, 3.6, 1.60311),
        (28.551, 1.2, None),
        (136.311, 5.0, 1.84666),  # 15
        (15.805, 2.7, None),
        (24.914, 3.8, 1.60342),
        (-45.166, 0.6, None),
        (-921.43, 1.5, 1.834),
        (100.298, d20, None),  # 20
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
