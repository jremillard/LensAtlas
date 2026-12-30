"""Zoom lens, 6 elements, 29.72 to 84.4 mm, f/4.6 to 10.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (12.98, 7.354208),
    2: (4.49, 38.186693),
    3: (2.09, 62.934384),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.00018184, 1.86655e-06, -1.22958e-08, 1.03601e-09),
    10: (4.39926, -8.67175e-06, 4.07873e-07, -1.23457e-08, 1.1979e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-36.644, 1.88, 1.72782),  # 1
        (626.012, 0.54, None),
        (-168.909, 4.81, 1.48749),
        (-12.198, 1.5, 1.882997),
        (-16.591, 0.95, None),  # 5
        (-80.783, 3.09, 1.48749),
        (-11.28, 0.75, None),
        (0.0, d8, None),
        (-53.451, 2.99, 1.72782),
        (-22.639, 3.74, None),  # 10
        (-10.531, 2.13, 1.804),
        (-90.846, d12, None),  # 12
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
