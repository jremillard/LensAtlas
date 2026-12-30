"""Zoom lens, 14 elements, 18.17 to 85.54 mm, f/2.1 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.91  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d24, d27
    1: (2.15, 24.96, 9.81, 1.75, 0.87, 9.878451),
    2: (15.95, 12.47, 7.39, 3.23, 2.74, 17.584531),
    3: (24.55, 2.96, 11.22, 3.35, 0.87, 27.023434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.7799e-06, 5.01516e-09, 5.35699e-11, -5.29843e-13),
    12: (-2.15051, -8.65229e-06, -1.02248e-07, 6.50805e-11, 0.0),
    14: (-0.0558052, 1.57142e-05, 1.54307e-07, -5.37125e-10, 0.0),
    25: (0.0, -4.07886e-05, 9.48193e-08, -4.32267e-10, -6.16086e-14),
}  # fmt: skip


def rows(d5, d11, d20, d22, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (44.867, 2.0, 1.84666),  # 1
        (33.933, 7.29, 1.497),
        (100.405, 0.15, None),
        (45.199, 4.53, 1.60311),
        (203.79, d5, None),  # 5
        (157.168, 1.2, 1.883),
        (13.08, 6.61, None),
        (-43.2, 0.9, 1.83481),
        (54.584, 0.12, None),
        (28.087, 3.05, 1.92286),  # 10
        (512.023, d11, None),
        (22.101, 3.03, 1.70154),
        (111.773, 0.12, None),
        (18.689, 5.81, 1.48749),
        (-50.93, 0.12, None),  # 15
        (34.404, 0.7, 1.84666),
        (12.329, 0.91, None),
        (16.867, 3.0, 1.56907),
        (70.034, 1.15, None),
        (0.0, d20, None),  # 20
        (-76.632, 2.7, 1.71736),
        (-26.085, d22, None),
        (-15.929, 0.7, 1.744),
        (-123.397, d24, None),
        (18.527, 5.09, 1.51633),  # 25
        (-5421.636, 0.52, 1.6779),
        (42.435, d27, None),  # 27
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
