"""Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.4-5.8, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d9, d12, d17, d20, d26
    1: (31.58, 16.25, 1.66, 15.4, 36.99),
    2: (19.45, 12.52, 3.99, 13.07, 43.61),
    3: (8.61, 6.26, 8.26, 8.81, 55.72),
    4: (1.4, 3.1, 14.76, 2.3, 74.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, -1.163e-07, -1.8732e-08, 3.0062e-11),
    6: (-1.0, -2.8609e-06, -2.6403e-08, 7.1114e-11),
    7: (-1.0, -9.5796e-06, -2.1e-08, 4.8454e-11),
    21: (-1.0, -2.0968e-05, -2.2282e-08, 5.4838e-11),
}  # fmt: skip


def rows(d9, d12, d17, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (282.135, 1.6, 1.713),  # 1
        (23.418, 0.2, 1.527),
        (17.581, 8.94, None),
        (102.77, 1.6, 1.6968),
        (29.83, 0.1, None),  # 5
        (20.83, 2.2, 1.52538),
        (21.503, 4.49, None),
        (51.142, 3.9, 1.84666),
        (147.819, d9, None),
        (42.416, 4.4, 1.60342),  # 10
        (-32.595, 1.6, 1.8061),
        (-441.748, d12, None),
        (78.284, 2.98, 1.51742),
        (-48.704, 0.1, None),
        (30.798, 4.46, 1.51742),  # 15
        (-37.106, 1.3, 1.84666),
        (174.35, d17, None),
        (909.325, 3.04, 1.69895),
        (-39.452, 1.3, 1.79952),
        (57.044, d20, None),  # 20
        (-3344.056, 4.55, 1.52538),
        (-21.541, 0.1, None),
        (790.017, 2.01, 1.55963),
        (886.113, 1.98, None),
        (-41.556, 1.5, 1.84666),  # 25
        (-72.183, d26, None),  # 26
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
