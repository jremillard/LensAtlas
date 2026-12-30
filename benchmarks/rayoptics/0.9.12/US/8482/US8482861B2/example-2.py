"""Zoom lens, 7 elements, 4.12 to 15.7 mm, f/2.88 to 5.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (17.45, 2.6, 1.5, 2.76),
    2: (4.13, 5.58, 3.24, 3.16),
    3: (1.21, 7.64, 7.18, 2.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.23375, 0.000302144, -1.38956e-06, 2.40245e-07, -4.44506e-09),
    3: (0.0, 7.97369e-05, 1.31876e-07, 7.57281e-08, -9.26333e-10),
    5: (-0.277657, -0.000224254, -3.1852e-06, -3.74995e-06, 1.40566e-07),
    10: (0.0, 0.00233025, 0.000261664, -1.74301e-05, 7.05706e-06),
    11: (0.0, 0.00151189, -0.000190729, 2.11061e-05, -1.48722e-06),
    12: (0.0, 0.00219812, -0.00016562, 1.47354e-05, -1.01551e-06),
    13: (0.0, -7.28085e-05, 1.34401e-05, -8.22095e-07, 1.61288e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-83.162, 1.1, 1.864),  # 1
        (5.728, 2.55, None),
        (17.292, 1.8, 2.0196),
        (136.719, d4, None),
        (6.51, 1.4, 1.76802),  # 5
        (9.427, 0.3, None),
        (4.614, 1.5, 1.59201),
        (-17.184, 0.1, None),
        (10.274, 0.6, 1.84666),
        (4.17, d10, None),  # 10
        (-27.567, 0.8, 1.73077),
        (29.117, d12, None),
        (69.054, 1.8, 1.7725),
        (-12.263, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, 0.62, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.32, None),  # 18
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
