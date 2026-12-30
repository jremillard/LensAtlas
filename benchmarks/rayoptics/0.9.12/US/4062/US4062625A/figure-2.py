"""Mirror lens for a copying machine, 191.6 mm F/5, 1:1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 334.5056  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (0.0, -2.920944e-07, 8.424988e-11, -2.455554e-14, -4.689589e-19, -2.034898e-22, -4.575145e-26, 3.638837e-30, -4.823551e-33, 4.574763e-37),
    6: (0.0, -3.274931e-07, 1.556604e-10, -5.175493e-14, -1.120906e-17, -4.257388e-21, -1.85022e-24, 6.496426e-28, -7.784723e-31, -8.208978e-37),
    8: (0.0, -3.274931e-07, 1.556604e-10, -5.175493e-14, -1.120906e-17, -4.257388e-21, -1.85022e-24, 6.496426e-28, -7.784723e-31, -8.208978e-37),
    9: (0.0, -2.920944e-07, 8.424988e-11, -2.455554e-14, -4.689589e-19, -2.034898e-22, -4.575145e-26, 3.638837e-30, -4.823551e-33, 4.574763e-37),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.969, 1.522),  # 1
    (0.0, 0.254, None),
    (59.6646, 10.27684, 1.522),
    (160.6804, 0.254, None),
    (64.056006, 8.12038, 1.592),  # 5
    (43.758104, 22.77364, None),
    (-1420.90394, -22.77364, "mirror"),
    (43.758104, -8.12038, 1.592),
    (64.056006, -0.254, None),
    (160.6804, -10.27684, 1.522),  # 10
    (59.6646, -0.254, None),
    (0.0, -5.969, 1.522),
    (0.0, -334.5055, None),  # 13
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
