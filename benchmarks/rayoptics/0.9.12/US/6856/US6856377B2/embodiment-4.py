"""Relay from the field stop to the mask in a wafer stepper, 1.5x, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 24.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.21139e-07, 1.70568e-11, -5.7567e-15, 3.60508e-19),
    6: (0.0, 1.65944e-08, -2.92836e-12, 4.88715e-17, 7.91354e-20),
    12: (0.0, 2.30189e-09, -6.23765e-15, 5.25144e-19, -1.14363e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.560289),  # 1
    (0.0, 5.312634, None),
    (-236.97636, 13.0, 1.560289),
    (230.60587, 28.427249, None),
    (-128.33718, 41.0, 1.560289),  # 5
    (-144.30322, 38.671058, None),
    (-835.56243, 49.0, 1.560289),
    (-244.65574, 2.0, None),
    (600.0, 50.0, 1.560289),
    (-655.08071, 622.894601, None),  # 10
    (1612.55882, 46.0, 1.560289),
    (-549.24551, 734.69448, None),
    (335.88422, 47.0, 1.560289),
    (7562.75817, 365.0, None),
    (0.0, 10.0, None),  # 15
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
