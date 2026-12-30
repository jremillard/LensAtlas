"""Zoom lens, 20 elements, 24.72 to 67.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d30, d32, d36
    1: (0.8, 22.28, 11.13, 3.14, 13.48, 12.452569),
    2: (14.02, 9.96, 5.98, 1.6, 12.55, 26.499564),
    3: (22.83, 2.4, 3.38, 1.5, 16.12, 31.693612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -3.55372e-06, -4.44156e-09, 2.42864e-11, -2.55074e-13, 5.39868e-16),
    21: (0.0, 1.70448e-06, 2.73805e-10, 3.65782e-11, -2.55152e-13, 4.67611e-16),
    30: (0.0, 2.15407e-05, 3.68704e-10, 1.79757e-10, -8.43371e-13, 2.53994e-15),
    33: (0.0, -3.0283e-05, 4.59403e-08, -1.39878e-10, -1.16192e-12, 2.72442e-15),
    34: (0.0, -3.07871e-05, 8.23526e-08, -3.67006e-10, 5.94084e-13, -2.60605e-16),
}  # fmt: skip


def rows(d5, d14, d23, d30, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (161.515, 2.1, 1.80809),  # 1
        (79.872, 6.59, 1.7725),
        (333.053, 0.15, None),
        (54.361, 6.22, 1.72916),
        (156.778, d5, None),  # 5
        (130.015, 1.35, 1.883),
        (18.616, 9.25, None),
        (-89.388, 1.3, 1.53775),
        (23.767, 4.12, 1.85478),
        (60.588, 4.64, None),  # 10
        (-65.476, 2.66, 1.883),
        (-32.068, 0.69, None),
        (-26.771, 1.35, 1.76802),
        (-50.891, d14, None),
        (0.0, 0.4, None),  # 15
        (91.577, 2.48, 1.883),
        (-304.082, 0.15, None),
        (37.554, 8.52, 1.497),
        (-28.731, 1.4, 1.95375),
        (-63.707, 1.02, None),  # 20
        (-96.704, 1.9, 1.76802),
        (65.0, 1.78, 1.90366),
        (132.291, d23, None),
        (27.626, 6.95, 1.497),
        (-102.616, 0.35, None),  # 25
        (83.438, 3.31, 1.59522),
        (-92.579, 0.15, None),
        (74.322, 5.83, 1.53775),
        (-29.356, 1.45, 1.854),
        (10000.0, d30, None),  # 30
        (69.619, 0.88, 1.95375),
        (26.524, d32, None),
        (-44.805, 1.7, 1.58313),
        (-3044.392, 0.15, None),
        (-500.0, 3.83, 2.00069),  # 35
        (-56.199, d36, None),  # 36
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
