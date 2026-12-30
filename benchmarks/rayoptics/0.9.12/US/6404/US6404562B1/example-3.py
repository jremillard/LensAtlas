"""Zoom lens, 5 elements, 36.5 to 67.5 mm, f/5.57 to 10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.31, 8.079717),
    2: (7.13, 21.442771),
    3: (3.3, 39.71793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-99.9238, 3.80295e-05, -1.9372e-06, 2.70973e-08, -2.32908e-10),
    4: (418.123, -3.50573e-05, 2.29666e-06, -2.55234e-08, 1.76102e-10),
    7: (52.634, 9.69222e-05, 1.24697e-06, -2.05866e-08, 3.11881e-10),
    8: (-23.4329, -2.39101e-06, 3.61704e-07, -1.52093e-08, 1.43974e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (44.77, 2.5, 1.525),  # 1
        (-48.668, 0.35, None),
        (-23.858, 1.5, 1.583),
        (190.892, 4.2, None),
        (101.042, 2.5, 1.51633),  # 5
        (-13.799, d6, None),
        (-63.191, 2.5, 1.497),
        (-64.448, 6.24, None),
        (-9.549, 1.5, 1.6968),
        (-20.316, d10, None),  # 10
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
out["bf_3"] = focus(lens)
print(json.dumps(out))
