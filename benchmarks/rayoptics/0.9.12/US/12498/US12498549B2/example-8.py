"""Zoom lens, 18 elements, 8.299 to 228.846 mm, f/1.97 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.41  # no value depends on it

POSITIONS = {  # object distance, d8, d17, d26, d31
    1: (1e10, 1.2, 69.73, 27.187, 6.905),
    2: (1e10, 62.527, 8.403, 32.392, 1.7),
    3: (1090.329, 62.527, 8.403, 12.737, 21.355),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    30: (1.1145907, 2.8679714e-06, -1.0014355e-05, -1.8606076e-07, 1.9750408e-08, -2.967269e-09, 3.0776368e-10, -2.5281232e-12, -1.232289e-12, -7.5667211e-14, 3.3601637e-15, 4.5335876e-16, -5.8180512e-17, 4.0154831e-18, -4.0160201e-19, -6.1673272e-21, 5.0595939e-21, 1.9022547e-22, -3.6468643e-23),
    31: (-0.13185603, 3.090593e-06, 8.8952142e-06, -8.1523859e-09, -1.8533851e-08, 9.5003652e-11, 3.0709727e-10, -5.4421958e-12, -6.8318477e-13, -1.2655837e-13, 6.4181553e-16, 7.478326e-17, -1.1772316e-17, 2.0440751e-18, 1.5425702e-19, 2.1713445e-20, -2.1854787e-21, 1.8546186e-22, -1.848036e-23),
}  # fmt: skip


def rows(d8, d17, d26, d31):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (180.52702, 2.7, 1.85883),  # 1
        (75.60409, 0.347, None),
        (75.60409, 12.886, 1.43875),
        (-1625.87395, 0.12, None),
        (83.20667, 10.234, 1.43875),  # 5
        (17969.20412, 0.12, None),
        (69.64537, 6.645, 1.78728),
        (173.67962, d8, None),
        (86.03681, 1.0, 1.90043),
        (12.67966, 5.735, None),  # 10
        (120.66104, 1.0, 1.90001),
        (36.72647, 1.93, None),
        (-83.8522, 6.01, 1.92001),
        (-12.80262, 1.01, 1.90043),
        (77.38733, 0.3, None),  # 15
        (27.11552, 3.674, 1.51635),
        (-177.62287, d17, None),
        (0.0, 3.0, None),
        (25.41443, 2.952, 1.518),
        (45.76584, 5.054, None),  # 20
        (-69.48798, 6.5, 1.64003),
        (-51.45286, 1.5, None),
        (66.41325, 6.689, 1.56417),
        (-25.16082, 0.0, None),
        (-25.23224, 1.548, 1.85105),  # 25
        (-495.35003, d26, None),
        (-50.94483, 4.62, 1.497),
        (-16.36385, 0.82, 1.89301),
        (-51.08547, 0.12, None),
        (55.13028, 6.563, 1.58313),  # 30
        (-22.06401, d31, None),
        (-20.47717, 6.01, 1.79521),
        (-13.21835, 1.975, 1.91801),
        (-20.86495, 2.0, None),
        (0.0, 33.0, 1.60859),  # 35
        (0.0, 13.2, 1.51633),
        (0.0, 8.128, None),  # 37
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
