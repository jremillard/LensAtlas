"""Zoom lens, 11 elements, 21.5 to 34.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (26.53, 39.3),
    2: (4.52, 52.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.956e-05, 1.5e-08, 2.614e-11, 2.83e-13),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (76.298, 2.4, 1.79668),  # 1
        (20.705, 4.35, None),
        (31.59, 2.0, 1.49823),
        (21.102, 4.0, None),
        (48.496, 2.0, 1.79668),  # 5
        (24.91, 5.58, None),
        (30.883, 3.0, 1.72825),
        (124.59, d8, None),
        (63.647, 1.8, 1.6727),
        (-84.941, 1.0, None),  # 10
        (0.0, 2.0, None),
        (28.866, 4.5, 1.6223),
        (-18.391, 1.0, 1.79668),
        (33.24, 0.1, None),
        (24.396, 3.5, 1.54739),  # 15
        (-38.669, 1.78, None),
        (-44.091, 7.0, 1.80518),
        (26.739, 2.0, None),
        (-69.572, 3.5, 1.50137),
        (-19.213, 0.4, None),  # 20
        (183.998, 2.8, 1.62041),
        (-53.387, d22, None),  # 22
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
print(json.dumps(out))
