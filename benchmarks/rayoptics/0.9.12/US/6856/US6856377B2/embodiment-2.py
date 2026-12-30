"""Relay from the field stop to the mask in a wafer stepper, 1.65x, 248 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 29.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.45803e-08, 1.17442e-12, 1.11309e-16, -9.08996e-21),
    13: (0.0, -5.36867e-10, -9.61133e-15, 2.90287e-18, -7.57484e-23),
    18: (0.0, 6.82176e-09, -1.99473e-13, 6.11477e-17, -2.97951e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.50839),  # 1
    (0.0, 21.114186, None),
    (-59.96455, 55.894461, 1.50839),
    (-200.0, 0.1, None),
    (-271.69694, 72.376371, 1.50839),  # 5
    (-162.27854, 0.1, None),
    (-1660.39217, 68.798551, 1.50839),
    (-260.0, 20.0, None),
    (-1834.57325, 50.0, 1.50839),
    (-372.31842, 749.248818, None),  # 10
    (1769.86775, 43.951905, 1.50839),
    (-456.85638, 161.545765, None),
    (-257.4346, 67.144322, 1.50839),
    (-335.18262, 329.920123, None),
    (375.0, 47.091327, 1.50839),  # 15
    (2334.56712, 280.0, None),
    (0.0, 24.068901, 1.50839),
    (-847.61554, 170.0, None),
    (0.0, 6.645109, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
