"""Zoom lens, 10 elements, 3 to 30 mm, f/1.81 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19, d24
    1: (0.6, 9.525, 6.914, 0.8, 1.854, 1.270075),
    2: (10.417, 4.284, 2.193, 1.5, 5.875, 1.269983),
    3: (23.269, 1.8, 1.5, 3.254, 4.814, 1.269397),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.00028051, -3.593e-06),
    18: (0.0, -0.00049126, -1.9754e-05),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (40.5746, 1.0005, 1.80518),  # 1
        (19.8939, 4.1324, 1.72),
        (125.3564, 0.15, None),
        (28.6682, 2.4117, 1.6968),
        (94.5524, d5, None),  # 5
        (67.4469, 0.7, 1.72916),
        (4.4654, 2.9269, None),
        (-16.2141, 0.7, 1.48749),
        (5.8247, 1.7414, 1.84666),
        (11.8089, d10, None),  # 10
        (0.0, d11, None),
        (7.2138, 2.5218, 1.66524),
        (29.3987, 0.562, None),
        (12.3117, 0.75, 1.84666),
        (5.8164, 0.4916, None),  # 15
        (6.5358, 3.8307, 1.48749),
        (-10.3752, d17, None),
        (6.8793, 1.0, 1.51633),
        (8.3071, d19, None),
        (0.0, 1.6, 1.5242),  # 20
        (0.0, 2.9, 1.54771),
        (0.0, 1.2, None),
        (0.0, 0.75, 1.48749),
        (0.0, d24, None),  # 24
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
