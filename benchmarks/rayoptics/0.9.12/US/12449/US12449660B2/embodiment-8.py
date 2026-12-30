"""Headset eyepiece, 5 elements, 25.42 to 24.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d22
    1: (5.845, 0.57),
    2: (0.5, 5.915),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -4.0082e-05, 2.9631e-07, -3.0455e-09, 1.8852e-11, -7.3407e-14, 1.57e-16, -1.3465e-19),
    3: (1.3242, -5.3827e-05, 1.069e-06, -7.6409e-09, 2.3987e-11, -2.7515e-14, 0.0, 0.0),
    4: (-0.099328, -7.7335e-05, 1.3451e-06, -9.0194e-09, 2.8909e-11, -3.3947e-14, -2.2088e-17, 6.2136e-20),
    5: (0.0, -6.9716e-05, 5.2013e-07, -2.9477e-09, 1.0134e-11, -1.9021e-14, 9.262e-18, 1.8312e-20),
    11: (-13.307, -2.4581e-05, 3.9578e-08, -4.3587e-11, 1.5074e-14, 0.0, 0.0, 0.0),
    12: (-21.991, -9.8415e-07, 1.8569e-10, -4.948e-12, 2.7655e-14, -7.8498e-17, 1.026e-19, -5.1703e-23),
    13: (-13.307, -2.4581e-05, 3.9578e-08, -4.3587e-11, 1.5074e-14, 0.0, 0.0, 0.0),
    21: (-13.307, -2.4581e-05, 3.9578e-08, -4.3587e-11, 1.5074e-14, 0.0, 0.0, 0.0),
    22: (-21.991, -9.8415e-07, 1.8569e-10, -4.948e-12, 2.7655e-14, -7.8498e-17, 1.026e-19, -5.1703e-23),
}  # fmt: skip


def rows(d5, d22):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 12.0, None),  # 1
        (84.681, 4.112, 1.545),
        (-40.94, 0.46, None),
        (-43.228, 2.979, 1.657),
        (-87.131, d5, None),  # 5
        (0.0, 0.1, 1.533),
        (0.0, 0.1, 1.533),
        (0.0, 0.1, 1.533),
        (0.0, 1.8, 1.657),
        (-402.954, 7.904, 1.545),  # 10
        (-63.736, 2.0, 1.657),
        (-93.761, -2.0, "mirror"),
        (-63.736, -7.904, 1.545),
        (-402.954, -1.8, 1.657),
        (0.0, -0.1, 1.533),  # 15
        (0.0, -0.1, 1.533),
        (0.0, 0.1, "mirror"),
        (0.0, 0.1, 1.533),
        (0.0, 1.8, 1.657),
        (-402.954, 7.904, 1.545),  # 20
        (-63.736, 2.0, 1.657),
        (-93.761, d22, None),
        (0.0, 0.1, 1.533),  # 23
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
