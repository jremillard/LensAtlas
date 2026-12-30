"""Microscope for masks of extreme ultraviolet lithography, 3 mirrors, 350x, second design. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 13.5  # nm
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it
DISTANCE = 724.7161632  # of the object

ASPHERES = {  # surface: K, A4
    1: (-0.13703, 9.7519e-13),
    2: (-1.5014, 3.1711e-07),
    3: (-9.1238, 1.0284e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-470.618831, -386.944702, "mirror"),  # 1
    (74.15451386, 962.2282986, "mirror"),
    (89.29603749, -1199.98299, "mirror"),  # 3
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
out["m"] = magnification(lens)
print(json.dumps(out))
