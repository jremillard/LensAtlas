"""Zoom lens, 12 elements, 36.2 to 77.2 mm, f/2.9 to 4.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d17, d23
    1: (4.5, 12.623, 8.295045),
    2: (15.315, 7.026, 18.006442),
    3: (20.235, 2.0, 34.692545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.5788e-05, 1.8165e-07, 2.0219e-10, 6.2863e-12),
}  # fmt: skip


def rows(d5, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.2, 1.78472),  # 1
        (85.519, 3.7, 1.58913),
        (2436.379, 0.2, None),
        (35.92, 4.5, 1.56873),
        (574.778, d5, None),  # 5
        (-49.356, 1.1, 1.72916),
        (18.495, 2.027, None),
        (24.76, 2.5, 1.80518),
        (-151.234, 2.0, None),
        (0.0, 2.0, None),  # 10
        (-567.531, 4.0, 1.53172),
        (-27.759, 1.432, None),
        (-19.077, 1.6, 1.80518),
        (58.976, 5.08, 1.60311),
        (-19.015, 0.2, None),  # 15
        (-242.238, 4.285, 1.617),
        (-20.359, d17, None),
        (-61.608, 3.2, 1.71736),
        (-26.124, 1.731, None),
        (-34.091, 1.8, 1.72916),  # 20
        (-340.771, 4.004, None),
        (-21.489, 2.1, 1.6968),
        (912.716, d23, None),  # 23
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
