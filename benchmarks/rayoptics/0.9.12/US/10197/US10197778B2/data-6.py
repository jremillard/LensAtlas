"""Zoom lens, 12 elements, 4.55 to 26.82 mm, f/1.82 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d11, d19, d21, d23
    1: (15.34, 17.64, 4.08, 2.84, 0.61),
    2: (20.43, 1.25, 3.95, 2.32, 12.56),
    3: (3.53, 1.2, 3.77, 1.55, 30.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.56184e-05, 3.77001e-07, -4.93177e-09, -6.61398e-11),
    14: (0.0, 7.28817e-06, 1.02043e-06, -2.06961e-08, 7.28757e-11),
    18: (0.0, -0.000178046, 2.77005e-07, -9.53773e-08, -1.70793e-09),
    19: (0.0, 0.000267227, 5.8856e-06, -3.01472e-07, 1.98075e-09),
}  # fmt: skip


def rows(d8, d11, d19, d21, d23):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (81.184, 1.7, 1.6968),  # 1
        (24.232, 3.3, None),
        (27.212, 1.3, 1.6968),
        (15.792, 9.55, None),
        (-509.58, 0.9, 1.59522),  # 5
        (25.972, 3.97, None),
        (19.772, 1.53, 1.95906),
        (26.298, d8, None),
        (-14.945, 1.0, 1.89286),
        (-13.068, 0.45, 1.6968),  # 10
        (-35.965, d11, None),
        (0.0, 0.31, None),
        (10.59, 4.4, 1.58313),
        (-63.791, 0.64, None),
        (13.792, 4.02, 1.497),  # 15
        (-15.737, 0.45, 1.90366),
        (15.45, 1.3, None),
        (9.506, 5.36, 1.4971),
        (60.521, d19, None),
        (36.387, 1.0, 1.95906),  # 20
        (497.918, d21, None),
        (-14.552, 0.6, 1.7495),
        (-58.27, d23, None),
        (0.0, 2.0, None),  # 24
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
# From surface 23, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
print(json.dumps(out))
