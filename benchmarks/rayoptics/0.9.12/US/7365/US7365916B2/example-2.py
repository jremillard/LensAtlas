"""Zoom lens, 13 elements, 12.3 to 23.3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.62  # no value depends on it

POSITIONS = {  # d9, d21
    1: (25.878, 37.96849),
    2: (9.804, 48.369491),
    3: (1.914, 58.029147),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-14.9624, 0.0, 7.0386e-07, 0.0, 1.2342e-10, 0.0, 2.3507e-13, 0.0, 4.7875e-16, 0.0, 1.3662e-19, 0.0, 0.0),
    2: (-1.6055, 2.6968e-05, -4.777e-06, 0.0, -3.1245e-09, 0.0, 1.2368e-12, 0.0, 3.3971e-15, 0.0, 1.6057e-17, 0.0, 4.1171e-21),
    3: (-1.6055, 2.6968e-05, -4.777e-06, 0.0, -3.1245e-09, 0.0, 1.2368e-12, 0.0, 3.3971e-15, 0.0, 1.6057e-17, 0.0, 4.1171e-21),
    7: (-0.6586, 2.5582e-05, 3.6794e-05, 0.0, -6.9701e-08, 0.0, 7.1618e-10, 0.0, -3.182e-12, 0.0, 1.9011e-17, 0.0, 3.2012e-18),
    20: (0.4732, 3.7935e-06, -3.8764e-06, 0.0, -6.0202e-08, 0.0, -9.0241e-10, 0.0, -1.9062e-12, 0.0, 0.0, 0.0, 0.0),
    21: (-0.3597, -8.1158e-07, -1.9195e-06, 0.0, -7.6231e-08, 0.0, -3.7054e-10, 0.0, -4.0392e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (78.092, 2.0, 1.74443),  # 1
        (19.627, 0.03, 1.55389),
        (19.627, 16.65, None),
        (242.623, 5.0, 1.58144),
        (-65.892, 1.5, 1.7725),  # 5
        (16.1, 0.1, 1.55389),
        (16.226, 4.8, None),
        (23.329, 4.0, 1.7552),
        (94.104, d9, None),
        (30.681, 0.9, 1.741),  # 10
        (16.891, 3.0, 1.54814),
        (-82.956, 3.43, None),
        (0.0, 1.0, None),
        (-4845.745, 9.0, 1.49782),
        (-11.96, 1.35, 1.804),  # 15
        (-24.952, 6.95, None),
        (774.899, 0.9, 1.8044),
        (20.088, 6.5, 1.49782),
        (-15.314, 1.0, None),
        (-19.829, 2.0, 1.60602),  # 20
        (-23.826, d21, None),  # 21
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
