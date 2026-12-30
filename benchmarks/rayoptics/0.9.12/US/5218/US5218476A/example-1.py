"""Zoom lens, 12 elements, 28.92 to 77.93 mm, f/3.6 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.0, 10.72, 8.51),
    2: (6.08, 5.2, 27.08),
    3: (11.46, 2.27, 48.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 4.6086379e-05, 8.2005465e-09, 1.018667e-09),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (33.539, 0.19, None),
        (36.02, 6.24, 1.6968),
        (-36.02, 0.1, None),
        (55.774, 2.16, 1.6968),  # 5
        (224.435, d6, None),
        (-19.015, 1.2, 1.83481),
        (11.851, 4.07, 1.80518),
        (-378.015, 0.61, None),
        (-35.419, 1.5, 1.53172),  # 10
        (-29.073, 1.94, None),
        (19.004, 6.7, 1.48749),
        (-11.083, 1.5, 1.80518),
        (-27.707, 0.26, None),
        (167.763, 2.4, 1.58913),  # 15
        (-18.09, d16, None),
        (-131.592, 3.0, 1.80518),
        (-19.663, 0.85, None),
        (-26.777, 1.3, 1.834),
        (1103.452, 3.63, None),  # 20
        (-11.955, 1.4, 1.7725),
        (-125.637, d22, None),  # 22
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
