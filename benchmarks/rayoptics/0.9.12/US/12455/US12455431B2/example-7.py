"""Camera lens, 9 elements, 8.15 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.39  # no value depends on it

POSITIONS = {  # object distance, d14, d16
    1: (1e10, 1.66, 2.72),
    2: (80.595, 2.65, 1.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00128833, 1.11092e-05, -1.34891e-05, 0.0),
    10: (0.0, -0.00599816, 0.000316302, -1.55071e-05, 0.0),
    13: (0.0, -0.00363957, 0.000134216, 1.35269e-06, 0.0),
    14: (0.0, 0.000612152, -4.63321e-05, 6.85976e-06, -3.34102e-08),
    17: (0.0, 0.000270834, 6.6823e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (14.048, 0.95, 1.90043),  # 1
        (18.98, 0.36, None),
        (15.515, 0.4, 1.497),
        (3.442, 3.44, None),
        (-7.034, 0.35, 1.6398),  # 5
        (9.868, 1.78, 1.883),
        (-8.501, 0.8, None),
        (0.0, 0.8, None),
        (9.932, 3.16, 1.55332),
        (-11.3, 0.55, None),  # 10
        (-11.094, 0.35, 1.69895),
        (16.182, 0.33, None),
        (10.346, 1.84, 1.76802),
        (-13.304, d14, None),
        (-169.196, 0.4, 1.95375),  # 15
        (20.16, d16, None),
        (28.135, 2.7, 1.5316),
        (-135.241, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.71, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 1.2, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
