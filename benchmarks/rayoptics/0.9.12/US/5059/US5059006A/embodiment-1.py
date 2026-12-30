"""Zoom lens, 10 elements, 36 to 102 mm, f/3.23 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d19
    1: (13.144, 12.969, 4.846534),
    2: (8.223, 3.897, 31.78888),
    3: (0.293, 0.919, 63.56331),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.244601e-06, 1.594573e-07, -1.71558e-09),
    17: (0.0, 2.604209e-05, 1.49654e-07, -1.165835e-11),
    19: (0.0, 4.551905e-07, -8.629262e-09, 2.03512e-11),
}  # fmt: skip


def rows(d4, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-63.377, 1.4, 1.755),  # 1
        (23.404, 1.14, None),
        (25.115, 4.59, 1.64769),
        (1765.771, d4, None),
        (21.326, 3.52, 1.713),  # 5
        (-40.733, 0.7, 1.84666),
        (-70.732, 0.9, None),
        (0.0, 0.8, None),
        (17.54, 2.08, 1.56384),
        (65.528, 0.81, None),  # 10
        (-41.12, 3.7, 1.834),
        (15.319, 2.4, None),
        (32.276, 2.56, 1.56384),
        (-21.358, d14, None),
        (-31.459, 4.26, 1.58144),  # 15
        (-15.771, 3.499, None),
        (-12.979, 2.174, 1.8042),
        (77.535, 6.256, 1.69895),
        (-50.846, d19, None),  # 19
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
