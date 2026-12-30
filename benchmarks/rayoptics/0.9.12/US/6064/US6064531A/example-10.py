"""Zoom lens, 7 elements, 25.6 to 72.7 mm, f/4.63 to 11.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.1, 10.011, 5.400271),
    2: (12.264, 1.0, 46.407154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.21945, 0.000207987, -3.80627e-06, 1.80825e-07, -3.20556e-09),
    13: (1.12658, -5.88716e-05, 1.15526e-06, -1.46559e-08, 1.33748e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.72, 1.8, 1.762),  # 1
        (19.45, 1.768, None),
        (59.523, 1.0, 1.84666),
        (23.164, d4, None),
        (0.0, 0.75, None),  # 5
        (-8.183, 1.279, 1.57501),
        (-16.126, 0.166, None),
        (108.336, 1.687, 1.60311),
        (-28.293, 0.2, None),
        (54.397, 2.6, 1.51633),  # 10
        (-11.5, d11, None),
        (-19.413, 2.2, 1.72151),
        (-15.735, 0.625, None),
        (-12.296, 1.5, 1.6968),
        (212.414, d15, None),  # 15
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
