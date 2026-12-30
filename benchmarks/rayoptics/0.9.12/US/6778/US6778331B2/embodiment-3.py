"""Zoom lens, 12 elements, 77.25 to 289.96 mm, f/4.6 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d22
    1: (2.09, 29.65, 58.975059),
    2: (41.03, 11.18, 73.172528),
    3: (47.23, 2.5, 87.563777),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, 7.089e-06, -1.8612e-09, 1.423e-11),
}  # fmt: skip


def rows(d6, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (76.154, 5.84, 1.51633),  # 1
        (849.794, 0.1, None),
        (90.032, 1.6, 1.80518),
        (54.587, 1.26, None),
        (66.472, 6.32, 1.51633),  # 5
        (14468.316, d6, None),
        (-358.787, 1.2, 1.734),
        (19.072, 4.78, 1.80518),
        (56.616, 2.77, None),
        (-53.066, 1.0, 1.8061),  # 10
        (203.804, d11, None),
        (40.67, 4.52, 1.51633),
        (-101.825, 0.1, None),
        (24.587, 5.64, 1.48749),
        (-207.47, 1.1, 1.80518),  # 15
        (47.627, 1.34, None),
        (53.671, 2.0, 1.52538),
        (62.57, 20.5, None),
        (45.515, 3.34, 1.64769),
        (-45.515, 4.19, None),  # 20
        (-24.623, 1.1, 1.804),
        (198.202, d22, None),  # 22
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
