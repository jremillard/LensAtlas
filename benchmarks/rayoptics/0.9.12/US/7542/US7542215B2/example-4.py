"""Zoom lens, 5 elements, 5.9 to 16.1 mm, f/3 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.88304, 6.71112, 2.219503),
    2: (5.98559, 9.27231, 2.219431),
    3: (0.67974, 13.96783, 2.219252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7139, 0.00032225, 9.3862e-08, 1.7764e-07, -2.1149e-09),
    6: (-100.0, 0.00178, 1.0296e-05, -3.0951e-06, -8.7885e-08),
    10: (-1.7543, -0.00065532, -2.1564e-05, 1.1368e-05, 8.707e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (39.1754, 0.8, 1.85135),  # 1
        (4.9052, 1.4855, None),
        (7.5398, 1.55, 1.84666),
        (16.691, d4, None),
        (4.8144, 1.8, 1.5917),  # 5
        (-85.3335, 0.1, None),
        (30.0, 2.0939, 1.84666),
        (5.7, 0.4, None),
        (-74.8182, 1.0, 1.6935),
        (-7.1904, d10, None),  # 10
        (0.0, 0.6, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
