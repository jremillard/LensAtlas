"""Relay from the field stop to the mask in a wafer stepper, 1.5x, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 25.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.70927e-08, 4.43278e-12, -3.43354e-16, 3.46932e-20),
    12: (0.0, 1.43095e-09, -3.39535e-15, 2.71042e-19, -7.8496e-24),
    14: (0.0, -2.47493e-09, -3.07173e-14, 3.75792e-19, -1.64443e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.560289),  # 1
    (0.0, 29.375557, None),
    (-63.87177, 31.1102, 1.560289),
    (-160.61224, 12.657986, None),
    (-175.0, 55.0, 1.560289),  # 5
    (-152.07942, 1.0, None),
    (-430.32581, 55.0, 1.560289),
    (-222.28946, 2.0, None),
    (1712.61401, 51.0, 1.560289),
    (-350.0, 801.57103, None),  # 10
    (550.0, 46.0, 1.560289),
    (-2983.73036, 282.830771, None),
    (0.0, 262.454464, None),
    (317.739, 47.0, 1.560289),
    (2257.2316, 365.0, None),  # 15
    (0.0, 10.0, None),  # 16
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
