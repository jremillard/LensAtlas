"""Zoom lens, 11 elements, 6.39758 to 62.70091 mm, f/2.805 to 3.5783. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.39641, 5.08854, 3.97879, 4.89041),
    2: (13.04725, 11.34911, 0.98395, 5.27789, 7.6959),
    3: (22.19659, 2.2, 0.8, 10.91343, 2.24422),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9798, 3.7702e-05, -2.0914e-07, 9.9962e-09, 0.0),
    19: (0.4553, -0.00017395, -6.7665e-06, 5.9083e-07, -1.6446e-08),
    20: (29.7506, -0.00016427, -9.5281e-06, 7.7745e-07, -1.9113e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (46.7372, 1.8, 1.84666),  # 1
        (30.7447, 0.16, None),
        (31.6872, 6.15, 1.497),
        (-376.2259, 0.15, None),
        (25.957, 4.25, 1.618),  # 5
        (97.5281, d6, None),
        (110.7491, 1.1, 1.883),
        (8.507, 4.2, None),
        (-22.1162, 0.85, 1.51823),
        (10.7795, 3.55, 1.84666),  # 10
        (63.0843, d11, None),
        (0.0, d12, None),
        (7.8179, 3.5, 1.618),
        (-9.9739, 0.8, 1.6968),
        (-29.5518, 0.2, None),  # 15
        (11.9593, 2.2, 1.48749),
        (77.5578, 0.8, 1.71736),
        (5.0858, d18, None),
        (11.3314, 2.9, 1.58913),
        (-50.6448, d20, None),  # 20
        (0.0, 1.2, 1.51633),
        (0.0, 1.1, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 25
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
