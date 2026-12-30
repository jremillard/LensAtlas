"""Zoom lens, 18 elements, 24.7 to 116.7 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d24, d30
    1: (2.2, 20.6, 9.7, 34.407991),
    2: (20.1, 9.1, 3.8, 53.519123),
    3: (42.7, 1.0, 1.0, 78.584011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (98.0, 7.2408e-06, -1.8956e-08, 5.6134e-11, -1.007e-13),
    14: (0.0, -8.9047e-07, -8.4549e-09, 2.4312e-11, 0.0),
    21: (0.0, 5.7687e-06, 4.968e-09, 0.0, 0.0),
    30: (0.0, 1.2876e-05, 1.5761e-08, -2.4246e-11, 1.2515e-13),
}  # fmt: skip


def rows(d5, d14, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (433.338, 1.5, 1.84666),  # 1
        (106.2717, 7.5, 1.603),
        (-488.5544, 0.2, None),
        (61.7947, 6.1, 1.816),
        (157.8314, d5, None),  # 5
        (172.2219, 0.2, 1.55389),
        (108.7589, 1.5, 1.83481),
        (16.828, 7.0, None),
        (-32.9635, 1.1, 1.83481),
        (90.39, 0.1, None),  # 10
        (49.7564, 5.0, 1.84666),
        (-28.7288, 1.0, None),
        (-21.6635, 1.1, 1.83481),
        (-59.2704, d14, None),
        (0.0, 0.2, None),  # 15
        (83.5572, 3.5, 1.755),
        (-63.1465, 0.2, None),
        (37.9829, 6.5, 1.603),
        (-29.174, 1.5, 1.84666),
        (-154.4508, 2.4, None),  # 20
        (-50.0, 0.1, 1.55389),
        (-50.0, 2.9, 1.84666),
        (-24.2674, 1.5, 1.795),
        (1552.3648, d24, None),
        (37.1161, 1.5, 1.85026),  # 25
        (23.1455, 6.0, 1.59319),
        (-70.725, 6.3, None),
        (293.8058, 5.0, 1.49782),
        (-29.7266, 2.0, 1.76546),
        (-147.4982, d30, None),  # 30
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
