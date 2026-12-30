"""Zoom lens, 26 elements, 9 to 360.01 mm, f/1.9 to 4.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d19, d24, d34, d39
    1: (0.95, 81.91, 1.52, 1.55, 2.0, 17.27),
    2: (56.06, 4.56, 22.78, 2.52, 2.0, 17.27),
    3: (0.95, 81.91, 1.52, 1.55, 17.77, 1.5),
    4: (56.06, 4.56, 22.78, 2.52, 17.77, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 6.78173e-06, -1.64418e-08, 4.33099e-11, -8.06613e-14),
    16: (0.0, -1.2029e-06, 3.64208e-10, -5.87647e-13, -3.85828e-15),
    24: (0.0, 5.44605e-06, -5.69542e-09, 1.00557e-11, -2.04577e-14),
}  # fmt: skip


def rows(d8, d15, d19, d24, d34, d39):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (404.629, 2.3, 1.85478),  # 1
        (105.179, 3.61, None),
        (108.777, 11.5, 1.43875),
        (-269.292, 0.15, None),
        (111.678, 9.05, 1.53775),  # 5
        (-982.312, 0.15, None),
        (67.29, 7.5, 1.76385),
        (161.936, d8, None),
        (5000.0, 1.2, 1.883),
        (17.616, 6.5, None),  # 10
        (-35.109, 7.0, 1.80809),
        (-13.732, 1.0, 1.883),
        (709.372, 0.15, None),
        (60.062, 3.0, 1.60342),
        (-133.969, d15, None),  # 15
        (78.483, 6.31, 1.60311),
        (-46.489, 0.3, None),
        (-44.453, 1.0, 1.8),
        (-133.06, d19, None),
        (45.097, 1.0, 1.85478),  # 20
        (29.152, 8.0, 1.43875),
        (-83.546, 0.16, None),
        (66.593, 6.45, 1.60311),
        (-53.784, d24, None),
        (0.0, 1.75, None),  # 25
        (-55.7, 0.8, 1.816),
        (24.618, 0.2, None),
        (20.37, 6.0, 1.80809),
        (-44.187, 1.5, None),
        (-29.303, 0.8, 1.755),  # 30
        (30.662, 5.95, None),
        (-106.467, 1.0, 1.92286),
        (39.036, 5.72, 1.58913),
        (-19.434, d34, None),
        (-231.927, 1.0, 1.883),  # 35
        (15.709, 4.36, 1.80809),
        (68.046, 1.68, None),
        (-49.798, 1.0, 2.001),
        (393.495, d39, None),
        (-111.985, 3.37, 1.62041),  # 40
        (-51.11, 0.2, None),
        (-2541.019, 3.53, 1.51633),
        (-91.131, 2.0, None),
        (60.098, 7.55, 1.497),
        (-62.54, 0.2, None),  # 45
        (41.567, 9.02, 1.497),
        (-57.111, 1.2, 1.85478),
        (-345.579, 5.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 50
        (0.0, 6.0, None),  # 51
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
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
