"""Projection television lens with a thin correction lens, 6 lenses, f = 67.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10
    1: (29.55,),
    2: (29.96,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -1.074e-06, -1.105e-09, 8.36e-13, -1.195e-15, 6.78e-19, -2.118e-22),
    9: (0.0, 1.299e-06, 1.361e-09, 1.851e-12, 6.225e-16, -3.643e-18, 1.561e-21),
    10: (0.0, 2.701e-06, 2.393e-09, 1.398e-12, 9.554e-16, -2.834e-18, 1.139e-21),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (64.117, 10.0, 1.491),  # 1
        (454.508, 7.933, None),
        (-88.724, 6.0, 1.62),
        (88.724, 2.29, None),
        (133.595, 15.0, 1.517),  # 5
        (-81.13, 0.1, None),
        (52.655, 20.0, 1.517),
        (-145.278, 11.189, None),
        (-81.119, 6.0, 1.491),
        (-65.972, d10, None),  # 10
        (-35.209, 3.2, 1.62),
        (-125.0, 7.53, 1.41),
        (0.0, -2.3007, None),  # 13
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
