"""Zoom lens, 9 elements, 56.81 to 193.97 mm, f/4.28 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d19
    1: (6.61, 48.16, 14.53, 43.99),
    2: (46.23, 19.13, 16.85, 70.7),
    3: (63.12, 0.89, 35.11, 70.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.49527e-05, 2.03514e-08, -1.19928e-10, 3.74233e-13, -3.03486e-16),
    4: (0.0, 1.7541e-05, 2.96142e-08, -1.50998e-10, 4.99115e-13, -3.21362e-16),
    13: (0.0, 2.91043e-05, 1.74713e-07, -3.10705e-10, 3.27734e-12, 4.95261e-15),
    14: (0.0, 4.9517e-05, 2.29269e-07, -3.51186e-10, 4.65228e-12, 9.88556e-15),
}  # fmt: skip


def rows(d4, d7, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (30.751, 2.87, 1.43875),  # 1
        (41.624, 0.15, None),
        (36.635, 1.98, 1.60209),
        (32.586, d4, None),
        (-58.633, 0.8, 1.7725),  # 5
        (36.359, 2.34, 2.00069),
        (91.649, d7, None),
        (0.0, 2.2, None),
        (28.745, 6.36, 1.497),
        (-60.396, 1.0, 2.00272),  # 10
        (-121.42, 11.26, None),
        (0.0, 0.1, None),
        (23.893, 2.57, 1.5311),
        (36.366, d14, None),
        (-1434.859, 1.6, 2.00069),  # 15
        (-37.229, 1.83, None),
        (-30.189, 0.7, 1.8061),
        (64.188, 4.0, None),
        (0.0, d19, None),  # 19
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
# From surface 18, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[17:-1])
print(json.dumps(out))
