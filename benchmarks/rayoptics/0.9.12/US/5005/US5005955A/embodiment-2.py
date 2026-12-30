"""Viewfinder, 3 elements, 10 to 18 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6
    1: (11.8219, 18.180304),
    2: (4.5059, 25.506384),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3, -0.0001195, 4.145e-06, -2.224e-07, -2.478e-09),
    6: (0.0, 0.0007988, 0.0001329, -1.317e-05, 9.13e-07),
}  # fmt: skip


def rows(d2, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (116.48, 1.3, 1.49108),  # 1
        (6.213, d2, None),
        (8.162, 3.0, 1.49108),
        (-24.126, 2.0, None),
        (-4.062, 2.0, 1.49108),  # 5
        (-3.977, d6, None),  # 6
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
