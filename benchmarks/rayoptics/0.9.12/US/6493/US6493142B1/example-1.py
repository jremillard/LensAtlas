"""Zoom lens, 10 elements, 24.7 to 70.3 mm, f/4.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d21
    1: (11.4, 5.944967),
    2: (3.7, 32.741584),
    3: (1.56, 53.956531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (3.58997, 0.000268073, 2.97074e-06, 7.36453e-08, 1.53459e-09),
    19: (3.58997, -9.88505e-06, 6.56131e-07, -2.62197e-08, 4.06418e-10),
}  # fmt: skip


def rows(d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (41.569, 1.52, 1.48749),  # 1
        (246.595, 0.68, None),
        (-44.018, 1.0, 1.806098),
        (452.832, 0.8, None),
        (-75.623, 1.52, 1.834),  # 5
        (-26.921, 0.2, None),
        (-29.974, 1.0, 1.696797),
        (331.371, 0.55, None),
        (100.078, 1.0, 1.72727),
        (92.291, 0.54, None),  # 10
        (-51.776, 3.4, 1.48749),
        (-7.244, 1.3, 1.799516),
        (-12.091, 1.1, None),
        (-51.345, 2.3, 1.48749),
        (-9.306, 0.5, None),  # 15
        (0.0, 0.1, None),
        (0.0, d17, None),
        (-40.61, 2.3, 1.72782),
        (-17.818, 3.02, None),
        (-9.012, 1.7, 1.804),  # 20
        (-76.462, d21, None),  # 21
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
