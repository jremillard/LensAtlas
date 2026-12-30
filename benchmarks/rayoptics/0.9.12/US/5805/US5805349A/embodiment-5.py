"""Retrofocus wide-angle lens, 9 elements, 1 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d9, d16
    1: (1e10, 0.56265, 0.125, 1.93777),
    2: (39.3527, 0.54335, 0.11535, 1.96683),
    3: (9.3881, 0.48458, 0.08597, 2.058319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8388, -0.09644, 0.045947, -0.081773, 0.066672),
}  # fmt: skip


def rows(d4, d9, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (27.6121, 0.1062, 1.840421),  # 1
        (0.7047, 0.9374, None),
        (3.0865, 0.2188, 1.860741),
        (-12.0267, d4, None),
        (2.7473, 0.2188, 1.4645),  # 5
        (-1.9382, 0.0063, None),
        (1.1586, 0.3438, 1.4645),
        (-0.9912, 0.125, 1.796681),
        (2.5041, d9, None),
        (0.0, 0.0938, None),  # 10
        (-3.9371, 0.3125, 1.796681),
        (1.3819, 0.25, 1.5168),
        (-0.9759, 0.0063, None),
        (3.0386, 0.0625, 1.80384),
        (0.9629, 0.3375, 1.48749),  # 15
        (-1.5346, d16, None),  # 16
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
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
