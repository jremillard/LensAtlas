"""Camera lens, 8 elements, 30.6 to 23.12 mm, f/2.88 to 4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d14
    1: (1e10, 1.8, 23.3),
    2: (51.048, 7.86, 17.24),
    3: (20.032, 15.39, 9.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.43298e-05, -1.60043e-06, 1.82193e-08, -8.42615e-11),
    2: (-7.607, 0.000382673, -5.84659e-06, 6.36029e-08, -3.11239e-10),
    11: (0.0, -3.52687e-05, -9.37214e-08, 3.67259e-09, -7.37681e-11),
    12: (0.0, 4.3442e-05, 2.66574e-08, 1.6438e-09, -5.34814e-11),
    13: (0.0, -8.70244e-05, 2.11602e-06, -3.29988e-08, 1.9976e-10),
    14: (0.0, -9.64721e-05, 1.81187e-06, -2.98767e-08, 1.83932e-10),
}  # fmt: skip


def rows(d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-132.122, 1.2, 1.58313),  # 1
        (13.974, 5.18, None),
        (27.759, 3.62, 1.801),
        (-30.669, 0.25, None),
        (-95.57, 1.2, 1.83481),  # 5
        (275.667, 4.45, None),
        (0.0, 7.47, None),
        (-10.861, 1.0, 1.7847),
        (-71.887, 3.59, 1.717),
        (-14.552, 0.43, None),  # 10
        (27.788, 5.38, 1.497),
        (-15.545, d12, None),
        (173.501, 1.0, 1.53071),
        (14.965, d14, None),
        (-749.082, 2.88, 1.91082),  # 15
        (-45.63, 14.9, None),
        (0.0, 6.08, 1.51633),
        (0.0, 0.75, None),  # 18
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
