"""Zoom lens, 7 elements, 3.899 to 10.924 mm, f/2.89 to 5.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (0.95, 7.6, 2.0),
    2: (2.603, 2.687, 5.26),
    3: (0.96, 1.229, 8.361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (7.326989, -0.0001485115, 1.764811e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.139682, 6.962799e-05, 3.917991e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-37.36785, -0.001871094, -0.0001483507, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (63.4419, -0.003331952, -4.11824e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.7662455, 0.002361634, 0.0002225963, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.866194, 0.0003997106, 0.0001382619, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.711727, -0.0004938584, -0.0002533721, -0.0001007973, -4.268523e-05, 0.0, 0.0, 0.0),
    13: (0.9378494, 0.004240434, 0.001138424, -7.430571e-05, -0.0001687414, -0.0001010466, -2.258784e-05, 3.513228e-05),
    15: (-4.067028, -0.00305735, 5.2586e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (15.237, 0.7, 1.5247),  # 1
        (5.737, 1.5, None),
        (0.0, 1.2, 1.84666),
        (-75.0, d4, None),
        (17.685, 1.0, 1.6209),  # 5
        (-33.575, 0.33, None),
        (-5.948, 0.5, 1.62),
        (25.102, d8, None),
        (0.0, 0.104, None),
        (2.426, 1.6, 1.497),  # 10
        (-8.84, 0.1, None),
        (7.012, 0.52, 1.585),
        (2.678, d13, None),
        (-9.7, 0.9, 1.5247),
        (-5.501, 0.32, None),  # 15
        (0.0, 0.3, 1.51633),
        (0.0, 3.697, None),  # 17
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
