"""Zoom lens, 12 elements, 46.088 to 77.2 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d17, d23
    1: (1e10, 7.73, 1.5, 12.66, 19.31),
    2: (1e10, 7.73, 1.5, 8.54, 30.08),
    3: (1e10, 7.73, 1.5, 1.96, 58.55),
    4: (2356.2, 7.16, 2.06, 12.66, 19.31),
    5: (2349.5, 7.16, 2.07, 8.54, 30.08),
    6: (2327.6, 7.16, 2.07, 1.96, 58.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.907e-07, -4.748e-08, -3.909e-10),
    14: (0.0, 1.638e-05, 9.765e-08, 6.324e-10),
    18: (0.0, -5.118e-06, -8.391e-09, -7e-13),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (99.912, 2.0, 1.6968),  # 1
        (19.343, 5.85, None),
        (514.005, 2.6, 1.48749),
        (-392.456, 0.55, None),
        (44.068, 3.2, 1.61969),  # 5
        (114.615, 8.38, None),
        (19.562, 3.2, 1.67243),
        (24.649, d8, None),
        (28.342, 3.73, 1.51639),
        (-33.857, 1.4, 1.80518),  # 10
        (581.621, 1.0, None),
        (-205.444, 1.2, 1.8091),
        (115.612, 2.68, 1.64627),
        (-30.243, d14, None),
        (268.394, 2.0, 1.51633),  # 15
        (-366.155, 1.5, None),
        (0.0, d17, None),
        (-112.079, 4.08, 1.60342),
        (-22.623, 1.07, None),
        (-33.742, 1.6, 1.7725),  # 20
        (-126.855, 4.58, None),
        (-19.239, 2.0, 1.7725),
        (-86.568, d23, None),  # 23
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
