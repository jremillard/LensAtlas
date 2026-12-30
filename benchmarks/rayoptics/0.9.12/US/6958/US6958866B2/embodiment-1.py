"""Zoom lens, 9 elements, 38.95 to 197.28 mm, f/6 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.11, 17.87, 8.551753),
    2: (17.36, 8.71, 45.185094),
    3: (27.82, 4.53, 81.340137),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -2.9116e-05, -5.6216e-07, 0.0),
    13: (0.0, -2.2984e-05, -1.218e-06, 1.8278e-08),
    14: (0.0, -0.00010139, -1.1224e-06, 1.0207e-08),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-31.082, 1.5, 1.84666),  # 1
        (-41.448, 0.1, None),
        (32.756, 2.99, 1.497),
        (-102.288, d4, None),
        (-15.383, 1.1, 1.804),  # 5
        (10.466, 4.02, 1.84666),
        (-68.244, 0.1, None),
        (54.563, 0.8, 1.84666),
        (9.932, 3.99, 1.58913),
        (-19.332, 1.0, None),  # 10
        (83.995, 3.12, 1.58913),
        (-24.572, d12, None),
        (-57.726, 3.6, 1.84666),
        (-25.834, 2.23, None),
        (-10.967, 2.0, 1.7725),  # 15
        (195.313, d16, None),  # 16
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
