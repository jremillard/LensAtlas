"""Zoom lens, 5 elements, 23.9 to 48.3 mm, f/5.9 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (7.6, 7.979217),
    2: (3.73, 29.68524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.526163, -0.0006890391, -3.878944e-06, -4.825356e-07, 1.091029e-10),
    4: (-0.281803, 4.509014e-06, 5.395135e-06, 1.326543e-07, 2.376744e-10),
    7: (-24.87527, -0.000211008, 3.546625e-05, -1.266724e-06, 2.289105e-08),
    8: (-10.164044, -0.001016392, 3.612525e-05, -1.03134e-06, 9.436932e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-13.602, 0.9, 1.80518),  # 1
        (-27.274, 1.44, None),
        (124.07, 1.2, 1.49023),
        (461.173, 1.03, None),
        (24.989, 3.4, 1.48749),  # 5
        (-7.437, d6, None),
        (-22.0, 2.4, 1.49023),
        (-11.598, 1.91, None),
        (-6.083, 1.0, 1.713),
        (-43.09, d10, None),  # 10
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
