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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.73802e-08, 2.9546e-12, -1.16621e-16, 4.34687e-22, 0.0),
    12: (0.0, 1.4389e-09, 2.83663e-14, -1.80112e-18, 4.52456e-23, -1.7136e-28),
    16: (0.0, 5.24949e-09, 1.69937e-13, -1.63315e-18, 5.55397e-24, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.50839),  # 1
    (0.0, 21.124917, None),
    (-59.9433, 50.810073, 1.50839),
    (-200.0, 1.8565, None),
    (-219.38541, 65.295175, 1.50839),  # 5
    (-157.05786, 2.026166, None),
    (-1400.0, 59.425234, 1.50839),
    (-260.0, 20.0, None),
    (-2500.0, 50.0, 1.50839),
    (-307.27793, 806.350295, None),  # 10
    (2731.17878, 43.951905, 1.50839),
    (-563.58811, 519.354282, None),
    (375.0, 47.091327, 1.50839),
    (1738.57272, 280.0, None),
    (0.0, 24.068901, 1.50839),  # 15
    (-862.97805, 170.0, None),
    (0.0, 6.645109, None),  # 17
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
