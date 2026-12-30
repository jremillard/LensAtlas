"""Zoom lens, 7 elements, 35.78 to 107 mm, f/2.8 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (28.83, 6.74, 18.290767),
    2: (12.29, 5.53, 29.778687),
    3: (0.24, 1.9, 64.21645),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 2.978e-05, -5.434e-06, -6.943e-06, 8.968e-08, -2.661e-08, -5.298e-10, 4.975e-11, 2.249e-12, -2.905e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -0.03497, 2.158e-05, -5.938e-05, 7.697e-07, -1.356e-08, -2.059e-08, -5.547e-10, 1.551e-10, 4.771e-12, 0.0, -3.289e-13, 0.0, 1.87e-15, 0.0, -8.291e-19),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-105.5, 1.97, 1.72),  # 1
        (32.25, 0.56, None),
        (22.77, 3.11, 1.68893),
        (39.83, d4, None),
        (41.72, 3.2, 1.57135),  # 5
        (-58.47, 0.2, None),
        (17.08, 3.29, 1.57135),
        (86.35, 1.93, None),
        (-54.28, 3.14, 1.84666),
        (20.02, 0.79, None),  # 10
        (37.61, 4.32, 1.68893),
        (-27.42, 1.64, None),
        (0.0, d13, None),
        (-30.0, 4.81, 1.68893),
        (-16.25, 3.26, None),  # 15
        (-70.84, 1.74, 1.66672),
        (-71.15, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
