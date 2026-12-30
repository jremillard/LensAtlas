"""Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.49  # no value depends on it

POSITIONS = {  # d7, d15, d16, d22, d25
    1: (1.53, 61.49, 21.95, 1.53, 2.0),
    2: (52.56, 10.46, 5.09, 7.06, 13.33),
    3: (60.18, 2.83, 4.75, 11.86, 8.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-4.3842, 6.16203e-05, -2.25115e-07, 7.6065e-10, -1.43164e-12, -3.13532e-15),
    18: (0.0, 2.58858e-06, -2.46758e-10, -1.24511e-10, 0.0, 0.0),
    23: (0.522433, -6.55339e-06, -1.37813e-08, -1.87726e-11, 6.4005e-13, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (212.7, 2.5, 1.8061),  # 1
        (78.174, 10.38, 1.497),
        (-1399.22, 0.17, None),
        (91.967, 5.88, 1.497),
        (389.034, 0.17, None),  # 5
        (69.802, 6.75, 1.59522),
        (314.192, d7, None),
        (-476.544, 1.6, 1.95375),
        (21.088, 5.0, None),
        (-111.384, 1.0, 1.76385),  # 10
        (44.791, 3.95, None),
        (-33.633, 1.0, 1.497),
        (1428.312, 0.2, None),
        (67.472, 4.14, 1.95906),
        (-110.897, d15, None),  # 15
        (0.0, d16, None),
        (19.52, 4.8, 1.55332),
        (-147.905, 8.83, None),
        (46.219, 0.8, 1.8061),
        (16.255, 1.23, None),  # 20
        (32.953, 3.0, 1.497),
        (249.227, d22, None),
        (22.434, 5.78, 1.55332),
        (-26.445, 0.8, 1.8061),
        (-65.356, d25, None),  # 25
        (390.954, 0.8, 1.497),
        (18.413, 20.2, None),
        (20.756, 3.21, 1.497),
        (629.234, 3.0, None),
        (0.0, 3.5, 1.51633),  # 30
        (0.0, 2.02, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
