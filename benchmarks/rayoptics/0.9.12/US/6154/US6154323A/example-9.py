"""Compact zoom with a diffractive surface, 39.34 to 101.33 mm, example 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (12.18031, 8.8),
    2: (6.34159, 29.46),
    3: (2.7, 62.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (252.707, 9.93041e-05, 6.93327e-07, -9.60319e-10, 1.26366e-10),
    7: (-26.9383, 7.45257e-05, -8.98532e-08, 1.6618e-08, 3.96775e-11),
    9: (-0.00314969, 1.10919e-08, -5.72024e-10, 4.69244e-12, 3.85573e-15),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (60.85682, 2.0, 1.49241),  # 1
        (119.05071, 2.55923, None),
        (-1570.55321, 1.5, 1.60342),
        (12.68943, 8.73457, 1.51633),
        (-12.5639, 1.0, None),  # 5
        (0.0, d6, None),
        (-37.67224, 2.0, 1.49241),
        (-42.6015, 0.0, 1001.0),
        (-42.60342, 5.90749, None),
        (-8.64077, 1.5, 1.62299),  # 10
        (-20.625, d11, None),  # 11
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
