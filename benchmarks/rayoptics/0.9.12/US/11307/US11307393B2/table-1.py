"""Zoom lens, 18 elements, 16.5 to 48.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d12, d15, d21, d24, d29
    1: (1.25, 6.218, 27.029, 1.491, 13.817, 39.247071),
    2: (10.231, 6.796, 11.477, 8.698, 6.61, 50.001593),
    3: (34.205, 8.317, 4.05, 13.562, 1.751, 61.926324),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.55019e-05, -2.2245e-08, 2.5137e-11, 1.87942e-15),
    12: (0.0, 3.29948e-06, -4.54242e-09, -6.26158e-11, 3.89206e-13),
    17: (0.0, -9.95529e-06, -2.30967e-09, -2.60998e-11, 9.49283e-14),
    18: (0.0, -1.02858e-06, -2.30427e-09, -3.63509e-11, 9.32441e-14),
    28: (0.0, -3.22716e-06, 5.53584e-09, -3.85931e-11, 8.74751e-14),
    29: (0.0, 1.10134e-06, -1.08719e-08, 2.37398e-12, -1.65988e-13),
}  # fmt: skip


def rows(d5, d12, d15, d21, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (349.94, 2.17, 1.85896),  # 1
        (125.0, 4.08, 1.741),
        (303.72, 0.15, None),
        (63.693, 6.42, 1.734),
        (198.47, d5, None),  # 5
        (123.44, 0.1, 1.5297),
        (68.456, 1.5, 1.804),
        (16.537, 8.56, None),
        (-51.212, 1.2, 1.804),
        (66.763, 5.0, 1.738),  # 10
        (-47.401, 0.12, 1.5297),
        (-44.02, d12, None),
        (-33.451, 0.9, 1.734),
        (33.451, 3.75, 1.85883),
        (-424.93, d15, None),  # 15
        (0.0, 1.4, None),
        (41.636, 6.2, 1.497),
        (-62.583, 0.2, None),
        (75.999, 6.88, 1.59522),
        (-33.02, 1.21, 1.84666),  # 20
        (-51.212, d21, None),
        (-140.16, 1.2, 1.801),
        (22.069, 4.32, 1.92286),
        (53.657, d24, None),
        (43.199, 1.1, 2.001),  # 25
        (19.825, 6.3, 1.497),
        (116.85, 0.32, None),
        (47.716, 7.65, 1.497),
        (-33.842, d29, None),  # 29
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
