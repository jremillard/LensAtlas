"""Zoom lens, 5 elements, 4.61 to 18.101 mm, f/2.717 to 5.788. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 14.5, 2.92),
    2: (5.226, 7.318, 5.876),
    3: (0.997, 1.777, 15.646),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3232422, 0.0002461558, -7.424809e-07, 1.668413e-08, -1.243675e-10, 0.0, 0.0, 0.0),
    2: (-0.05487345, 8.144623e-05, 1.871189e-06, -1.178571e-08, -1.799687e-11, -2.409216e-12, 2.097088e-15, 0.0),
    5: (-2.0, -0.0009365247, -4.235107e-05, -2.385914e-06, 5.927485e-08, 7.223636e-09, -5.353479e-11, 0.0),
    6: (0.5, -0.001361759, -7.293523e-05, 3.336044e-07, 1.657809e-07, 0.0, 0.0, 0.0),
    10: (-0.7513911, 0.001000158, -8.289912e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.7798179, 0.0, -1.600505e-06, -1.305265e-07, 4.887785e-08, 0.0, 0.0, 0.0),
    12: (-1.5, 0.0001072264, 4.757766e-06, -1.264428e-06, -6.033042e-07, 0.0, 0.0, 0.0),
    13: (0.9478743, 0.001695413, 0.0002156536, -8.104906e-06, -9.909974e-07, 2.607879e-07, 1.583277e-08, -2.014458e-09),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.519, 0.9, 1.5247),  # 1
        (9.086, 5.0, None),
        (0.0, 11.0, 1.713),
        (0.0, d4, None),
        (14.595, 1.4, 1.6142),  # 5
        (-221.684, 0.65, None),
        (-8.49, 0.68, 1.618),
        (18.422, d8, None),
        (0.0, 0.14, None),
        (3.614, 2.21, 1.497),  # 10
        (-14.898, 0.07, None),
        (8.288, 0.72, 1.6142),
        (3.96, d13, None),
        (0.0, 0.3, 1.51633),
        (0.0, 7.1708, None),  # 15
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
