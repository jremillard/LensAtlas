"""Zoom lens, 8 elements, 10 to 27 mm, f/3.47 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.78385, 13.98095, 2.400407),
    2: (10.15898, 19.49597, 2.400629),
    3: (0.71465, 32.73202, 2.401413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4094, 1.4085e-05, 1.0271e-07, -3.6073e-10, 5.9656e-12),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (28.1906, 1.0, 1.76802),  # 1
        (8.3114, 5.678, None),
        (65.2135, 1.0, 1.64),
        (21.2771, 2.7043, None),
        (16.8342, 2.0978, 1.84666),  # 5
        (28.4975, d6, None),
        (19.3977, 1.5319, 1.755),
        (-67.033, 1.0, None),
        (0.0, 1.0, None),
        (16.7695, 2.3518, 1.603),  # 10
        (-14.6803, 6.0, 1.883),
        (13.0479, 0.5, None),
        (32.6939, 1.0, 1.801),
        (9.1397, 3.9018, 1.6779),
        (-16.5906, d15, None),  # 15
        (0.0, 3.57, 1.5168),
        (0.0, d17, None),  # 17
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
