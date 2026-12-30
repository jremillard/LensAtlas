"""Zoom lens, 4 elements, 25.6 to 72.9 mm, f/5.84 to 10.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (11.54, 5.49046),
    2: (6.225, 19.050259),
    3: (1.96, 50.036334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00013978, 6.8411e-06, 1.0693e-08, -9.1714e-10, -4.9494e-11, 0.0),
    2: (0.0, 9.5216e-05, 5.1358e-06, 4.6181e-07, -2.3276e-08, 4.5202e-10, 0.0),
    6: (0.0, 8.9456e-05, -1.0848e-06, 3.5978e-07, -1.3663e-08, 2.12e-10, -1.1339e-12),
    7: (0.0, -1.4647e-05, 7.6009e-07, 5.0691e-08, 7.8688e-12, -4.3403e-11, 5.5865e-13),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-17.109, 1.7, 1.84506),  # 1
        (-24.144, 3.2, None),
        (198.91, 2.93, 1.48749),
        (-8.981, 1.0, None),
        (0.0, d5, None),  # 5
        (-54.426, 2.7, 1.5834),
        (-19.497, 3.05, None),
        (-9.116, 0.8, 1.8061),
        (-66.494, d9, None),  # 9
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
