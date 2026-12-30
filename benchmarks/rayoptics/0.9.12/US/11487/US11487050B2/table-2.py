"""Eyepiece, 3 elements, 63.48 mm, f/18.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1
    1: (10.0,),
    2: (20.0,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.89729e-06, -8.84019e-10, -1.25103e-12, 1.57785e-15),
    3: (0.0, 8.01465e-06, -1.13123e-08, 6.33741e-12, 0.0),
    7: (0.0, -1.82721e-06, 2.989e-09, -7.03142e-13, 0.0),
}  # fmt: skip


def rows(d1):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (0.0, 11.72, 1.48749),
        (-39.013, 0.5, None),
        (-104.408, 3.2, 1.634),
        (-550.468, 0.5, None),  # 5
        (-550.0, 5.0, 1.5311),
        (-55.766, 60.66, None),  # 7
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
