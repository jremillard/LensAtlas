"""Zoom lens, 18 elements, 19.045 to 268.977 mm, f/3.59 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d28, d31
    1: (1.828, 31.843, 1.576, 7.287, 1.958, 35.273648),
    2: (28.482, 7.71, 6.092, 2.774, 9.483, 60.429015),
    3: (71.318, 1.422, 6.564, 2.298, 1.985, 91.85575),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (61.412, 2.5482e-05, -4.1642e-08, 9.8372e-10, -8.7731e-12, 2.7162e-14),
    23: (0.0, -8.1762e-06, -3.7556e-09, -1.3241e-10, 6.2634e-13, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (87.215, 1.576, 1.84666),  # 1
        (62.595, 8.908, 1.48749),
        (1135.977, 0.131, None),
        (78.697, 5.383, 1.48749),
        (378.711, d5, None),  # 5
        (66.428, 1.182, 1.8042),
        (15.779, 7.183, None),
        (-40.121, 1.182, 1.8042),
        (60.192, 1.918, None),
        (35.463, 4.379, 1.84666),  # 10
        (-50.277, 0.889, None),
        (-29.56, 1.182, 1.7725),
        (329.661, d13, None),
        (26.18, 3.243, 1.618),
        (89.539, 0.168, 1.5138),  # 15
        (171.097, 2.487, None),
        (0.0, 1.313, None),
        (50.692, 1.182, 1.84666),
        (25.518, 5.838, 1.497),
        (-32.203, d20, None),  # 20
        (-104.742, 1.182, 1.7725),
        (16.159, 3.693, 1.68893),
        (56.365, d23, None),
        (121.993, 3.526, 1.58913),
        (-30.29, 0.131, None),  # 25
        (29.497, 5.64, 1.54814),
        (-24.201, 1.313, 1.92119),
        (-159.522, d28, None),
        (363.383, 1.924, 1.84666),
        (-76.338, 1.182, 1.7725),  # 30
        (36.527, d31, None),  # 31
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
print(json.dumps(out))
