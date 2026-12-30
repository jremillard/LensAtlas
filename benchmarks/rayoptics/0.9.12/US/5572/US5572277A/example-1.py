"""Zoom lens, 14 elements, 4 to 38.8 mm, f/1.8 to 2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d24
    1: (0.8, 12.562, 6.712, 0.801, 1.357, 1.27),
    2: (16.143, 5.414, 3.282, 2.203, 3.385, 1.27),
    3: (25.223, 1.86, 1.852, 5.889, 1.13, 1.27),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.0001672, -1.4393e-06),
    17: (0.0, -0.00066806, -4.1146e-06),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (38.7998, 1.0, 1.84666),  # 1
        (25.2433, 5.563, 1.60311),
        (129.0188, 0.15, None),
        (28.5316, 3.5166, 1.60311),
        (90.8401, d5, None),  # 5
        (71.8525, 0.8, 1.6968),
        (6.1802, 4.0886, None),
        (-65.4944, 0.8, 1.48749),
        (6.1694, 2.2396, 1.80518),
        (9.6531, d10, None),  # 10
        (0.0, d11, None),
        (8.5843, 2.8787, 1.66524),
        (-698.1691, 0.5, None),
        (11.0026, 1.0, 1.84666),
        (5.3377, 4.5348, 1.48749),  # 15
        (-19.2158, d16, None),
        (19.4525, 1.5, 1.48749),
        (16.8369, d18, None),
        (0.0, 0.77, 1.54771),
        (0.0, 1.6, 1.5242),  # 20
        (0.0, 1.86, 1.54771),
        (0.0, 1.0, None),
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
