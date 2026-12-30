"""Zoom lens, 8 elements, 4.41 to 13.24 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (1e10, 13.30207, 4.11833, 0.56074),
    2: (1e10, 3.83944, 1.56989, 6.6868),
    3: (1e10, 1.0996, 2.20463, 10.92554),
    4: (100.0, 13.30207, 3.67469, 1.00438),
    5: (100.0, 3.83944, 0.54024, 7.71645),
    6: (100.0, 1.0996, 0.21287, 12.9173),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00073055, 1.4909e-05, 1.3224e-06),
    10: (0.0, -0.00022984, -2.1835e-05, 7.9507e-07),
    15: (0.0, 0.001851, -9.5323e-06, 4.1304e-05),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (14.7934, 2.096, 1.7725),  # 1
        (4.5435, 2.7386, None),
        (13.0787, 0.8405, 1.58313),
        (6.3354, 1.1498, None),
        (7.3765, 1.2782, 1.76182),  # 5
        (11.294, d6, None),
        (0.0, 0.0, None),
        (25.9146, 1.1797, 1.6935),
        (756.1108, 0.4844, None),
        (4.5059, 1.712, 1.741),  # 10
        (22.9535, 0.5539, None),
        (46.0232, 1.4469, 1.80518),
        (4.4336, 0.5653, None),
        (10.6033, 0.9423, 1.6935),
        (236.81, d15, None),  # 15
        (7.1938, 1.1173, 1.51633),
        (14.3445, d17, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.36, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 22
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
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
