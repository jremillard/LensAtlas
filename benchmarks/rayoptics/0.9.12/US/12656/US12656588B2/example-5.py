"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/1.95 to 2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25
    1: (37.676, 20.53, 1.982, 14.587, 1.0, 0.8),
    2: (6.02, 1.0, 25.847, 3.985, 15.0, 24.466),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-1.064, -4.543884e-05, 5.142926e-08, -1.981882e-11, -6.325852e-15, -6.608506e-18, 6.220969e-21, 1.003789e-23, 8.495362e-27, -1.861311e-29),
    4: (-1.322, -4.144394e-05, 6.291342e-08, -4.604434e-11, 1.196304e-14, -7.291598e-18, -6.518703e-21, 2.227396e-23, 1.002368e-26, -2.903444e-29),
    16: (-0.324, -1.321671e-05, -5.59002e-08, 6.385357e-10, -7.381142e-12, 4.692765e-14, -1.367595e-16, 9.464307e-29, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (92.939, 2.0, 1.5558),  # 1
        (32.537, 3.665, None),
        (15.549, 3.0, 1.535),
        (12.523, 14.297, None),
        (-557.265, 2.0, 1.497),  # 5
        (66.36, d6, None),
        (397.982, 3.481, 1.6641),
        (-227.693, 0.8, None),
        (62.986, 10.058, 1.7434),
        (-64.323, 1.2, 1.7561),  # 10
        (-526.631, d11, None),
        (46.208, 6.694, 1.497),
        (-288.115, d13, None),
        (-256.013, 1.5, 1.5242),
        (40.96, d15, None),  # 15
        (-24.492, 1.4, 1.5831),
        (-82.584, 1.282, None),
        (-816.161, 1.2, 1.8),
        (66.8, 6.229, 1.497),
        (-22.381, d20, None),  # 20
        (-30.878, 1.2, 1.76),
        (61.12, 6.54, 1.497),
        (-50.075, 0.5, None),
        (257.848, 7.248, 1.776),
        (-41.149, d25, None),  # 25
        (57.577, 6.026, 1.497),
        (-556.091, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, 10.36, None),  # 29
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
print(json.dumps(out))
