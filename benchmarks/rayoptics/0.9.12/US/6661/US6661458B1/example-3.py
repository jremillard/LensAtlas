"""Zoom lens, 16 elements, 18.5 to 174.99 mm, f/2.82 to 5.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d6, d14, d23, d32
    1: (1.4612, 42.4839, 7.3029, 20.271209),
    2: (13.6059, 12.8483, 2.4399, 53.6133),
    3: (36.1316, 0.6, 0.15, 73.252895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, 3.76611e-06, 3.25326e-11, -1.70986e-11, 4.20805e-14),
    18: (-1.78345, -4.01049e-06, -5.5449e-08, -3.14396e-11, -2.72846e-12),
    29: (10.1546, 2.77112e-05, 9.60025e-09, 1.57584e-10, -1.10775e-12),
}  # fmt: skip


def rows(d6, d14, d23, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (99.5174, 2.3, 1.84666),  # 1
        (63.0842, 0.5, None),
        (64.527, 8.1915, 1.497),
        (-332.3172, 0.2, None),
        (47.6076, 5.4456, 1.48749),  # 5
        (199.1227, d6, None),
        (256.137, 1.0, 1.7432),
        (18.9562, 7.4421, None),
        (-38.4224, 1.0, 1.6968),
        (57.1666, 0.15, None),  # 10
        (42.7956, 5.011, 1.84666),
        (-47.3345, 1.3662, None),
        (-27.8501, 1.2, 1.6968),
        (-227.3164, d14, None),
        (0.0, 0.15, None),  # 15
        (20.0903, 4.6869, 1.497),
        (-244.871, 8.2941, None),
        (30.0536, 2.8213, 1.48749),
        (-276.454, 0.8582, None),
        (-43.3485, 1.2, 1.717),  # 20
        (-191.5603, 2.4059, None),
        (-32.0379, 1.2, 1.72825),
        (53.5963, d23, None),
        (26.4185, 6.5, 1.72),
        (-73.134, 2.0972, None),  # 25
        (73.2866, 4.2122, 1.497),
        (-28.2129, 0.7581, None),
        (-23.8555, 1.2, 1.68893),
        (101.489, 7.3624, None),
        (71.8406, 3.1036, 1.84666),  # 30
        (-71.9073, 1.2, 1.7859),
        (208.9053, d32, None),  # 32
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
