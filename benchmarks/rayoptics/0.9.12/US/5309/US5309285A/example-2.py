"""Zoom lens, 6 elements, 39.02 to 60 mm, f/4.5 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.5, 13.87),
    2: (5.5, 25.61),
    3: (3.13, 36.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.00011530464, 2.6590589e-07, 1.5997148e-08),
    8: (0.0, 4.4356893e-05, 2.9611274e-07, 2.7092752e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (20.0, 1.82, 1.51633),  # 1
        (26.228, 1.42, None),
        (-323.262, 1.2, 1.49186),
        (50.83, 6.39, None),
        (69.994, 3.19, 1.55963),  # 5
        (-9.284, 1.38, 1.80518),
        (-13.135, d7, None),
        (-26.547, 1.9, 1.58547),
        (-17.852, 4.84, None),
        (-9.951, 1.4, 1.58313),  # 10
        (-65.802, d11, None),  # 11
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
