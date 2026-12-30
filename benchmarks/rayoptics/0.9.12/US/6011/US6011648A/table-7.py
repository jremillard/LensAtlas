"""Zoom lens, 3 elements, 36 to 58.5 mm, f/5.8 to 9.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (14.798, 13.692218),
    2: (11.379, 24.529767),
    3: (8.7, 38.330583),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00078927, 1.1393e-06, -1.4705e-07, -1.089e-10, 4.7116e-11, -1.9103e-11),
    2: (0.0, -0.00055901, 4.5074e-06, 4.1561e-08, -4.7538e-10, -1.0504e-10, 0.0),
    6: (0.0, 0.0004771, -1.1552e-05, 4.0407e-07, -1.4217e-08, 2.3489e-10, -1.3333e-12),
    7: (0.0, 0.0002787, -4.2449e-06, 3.7276e-10, 2.0256e-10, 1.6134e-12, -1.7528e-14),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (16.867, 1.6, 1.62017),  # 1
        (9.598, 3.2, None),
        (-120.44, 3.41, 1.5251),
        (-7.911, 1.533, None),
        (0.0, d5, None),  # 5
        (-11.896, 1.0, 1.5251),
        (-130.746, d7, None),  # 7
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
