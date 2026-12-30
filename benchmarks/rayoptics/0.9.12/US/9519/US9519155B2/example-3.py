"""Zoom lens, 13 elements, 18.5 to 53.5 mm, f/3.6 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (32.3, 2.6, 12.1, 38.163522),
    2: (9.7, 8.0, 6.7, 51.74554),
    3: (2.2, 12.2, 2.5, 67.555832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.71636e-05, 7.7696e-08, -1.73581e-10, 1.2795e-12),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (115.45, 1.9, 1.5168),  # 1
        (15.601, 0.2, 1.55389),
        (13.3, 10.0, None),
        (-145.545, 1.5, 1.62299),
        (39.812, 1.1, None),  # 5
        (28.306, 3.1, 1.78472),
        (67.883, d7, None),
        (29.022, 0.9, 1.84666),
        (16.347, 4.3, 1.51823),
        (-31.176, 0.1, None),  # 10
        (23.44, 1.8, 1.5168),
        (59.408, d12, None),
        (0.0, 2.9, None),
        (-36.2, 2.8, 1.85026),
        (-11.078, 0.8, 1.804),  # 15
        (114.994, 3.0, None),
        (-68.0, 1.4, 1.48749),
        (0.0, d18, None),
        (-125.598, 3.2, 1.51742),
        (-20.199, 0.1, None),  # 20
        (72.314, 5.3, 1.48749),
        (-16.608, 1.3, 1.85026),
        (-44.265, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
