"""Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (14.689, 3.271, 0.7202458),
    2: (4.95, 4.536, 1.743775),
    3: (0.714, 9.744, 1.684561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.957842, 0.0004564, 3.7721e-05, -2.7034e-06, 1.2077e-07, -2.0555e-09),
    6: (2.9934, -0.0017251, -5.214e-05, -5.525e-06, 8.1274e-07, -6.5613e-08),
    12: (-0.79607, -0.00018824, 1.5999e-05, 1.0173e-05, -1.3747e-06, 5.5848e-08),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (24.41, 0.6, 1.77377),  # 1
        (4.632, 2.76, None),
        (8.453, 1.18, 1.84666),
        (13.342, d4, None),
        (0.0, 1.0, None),  # 5
        (7.302, 1.5, 1.58913),
        (-11.987, 0.1, None),
        (3.463, 1.162, 1.48749),
        (7.545, 0.6, 1.62588),
        (6.356, 0.6, 1.84666),  # 10
        (2.584, d11, None),
        (7.28, 1.538, 1.48749),
        (-27.93, 0.6, None),
        (0.0, 1.7, 1.5168),
        (0.0, d15, None),  # 15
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
