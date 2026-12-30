"""Zoom lens, 9 elements, 38.875 to 170.505 mm, f/5.4 to 15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (2.0, 3.62892, 6.7106, 7.182453),
    2: (7.19289, 2.63768, 4.14546, 24.378449),
    3: (16.38487, 4.16286, 0.65343, 53.067974),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.5822e-06, -7.2087e-08, 3.9598e-09, -3.9823e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    8: (0.0, -8.9744e-05, -2.1252e-06, 2.0142e-07, -8.101e-09),
    12: (0.0, 7.5275e-05, -4.368e-07, -2.7804e-08, 4.7168e-10),
    13: (0.0, 0.00039428, 2.6694e-06, -6.1052e-08, 1.5157e-09),
    16: (0.0, 2.934e-05, 1.0814e-07, -1.0943e-08, 6.8944e-11),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (13.5596, 2.5556, 1.497),  # 1
        (-30.3701, 0.1, None),
        (-30.7258, 1.0, 1.788),
        (102.1466, d4, None),
        (-28.3624, 0.8475, 1.788),  # 5
        (34.6645, 1.1855, None),
        (0.0, 0.6, None),
        (30.498, 0.8234, 1.72825),
        (-24.0049, d9, None),
        (47.4414, 0.7786, 1.80518),  # 10
        (11.8417, 4.0, 1.48749),
        (-9.8436, d12, None),
        (-8.3684, 0.7, 1.788),
        (68.8908, 0.1, None),
        (68.9885, 3.7, 1.84666),  # 15
        (-20.6437, 3.8, None),
        (-9.8902, 0.77, 1.788),
        (-21.7642, d18, None),  # 18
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
