"""Zoom lens, 8 elements, 25.5 to 48.8 mm, f/4.06 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17
    1: (24.08972, 3.35689, 45.70261),
    2: (10.8308, 3.35689, 55.09248),
    3: (0.76648, 3.35689, 68.73252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
    8: (-0.8067, -7.475e-17, 9.1543e-09, -5.2379e-16, -2.2654e-12),
}  # fmt: skip


def rows(d6, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (71.0328, 2.6507, 1.6935),  # 1
        (15.2512, 5.85, None),
        (39.9917, 2.3412, 1.79668),
        (25.5024, 4.4493, None),
        (25.1339, 4.0233, 1.73037),  # 5
        (51.1596, d6, None),
        (222.6881, 2.1985, 1.49782),
        (-37.7354, d8, None),
        (0.0, 0.1, None),
        (19.7647, 5.0, 1.54813),  # 10
        (-44.7509, 0.9, None),
        (-26.307, 7.2, 1.75692),
        (24.8929, 1.75, None),
        (-61.2128, 2.7159, 1.59318),
        (-21.3699, 0.7, None),  # 15
        (-42.1064, 2.0333, 1.49782),
        (-19.9963, d17, None),  # 17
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
