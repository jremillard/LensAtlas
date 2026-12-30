"""Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (42.81, 3.46, 15.4, 37.02),
    2: (25.2, 6.88, 11.98, 42.2),
    3: (12.15, 12.01, 6.85, 49.59),
    4: (4.4, 16.86, 2.0, 59.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.3784e-05, -3.1853e-09, -1.2123e-10),
    17: (-1.0, -1.5466e-05, 6.8345e-12, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (35.799, 1.66, 1.7725),  # 1
        (16.076, 9.38, None),
        (607.468, 1.5, 1.72916),
        (26.97, 2.64, None),
        (42.654, 2.22, 1.52538),  # 5
        (34.745, 3.84, None),
        (90.42, 4.35, 1.80518),
        (-192.864, d8, None),
        (51.831, 3.5, 1.48749),
        (-43.865, 1.86, None),  # 10
        (35.592, 4.8, 1.48749),
        (-23.007, 1.3, 1.65199),
        (-102.151, d13, None),
        (-51.739, 2.35, 1.80518),
        (-16.71, 1.2, 1.762),  # 15
        (94.531, d16, None),
        (108.561, 0.1, 1.52972),
        (108.561, 4.49, 1.618),
        (-30.142, 0.23, None),
        (-256.211, 1.3, 1.801),  # 20
        (21.927, 5.62, 1.48749),
        (-52.38, d22, None),  # 22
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
