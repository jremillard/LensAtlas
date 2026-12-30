"""Viewfinder, 5 elements, 9 to 16.2 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8
    1: (7.0753, 0.4408),
    2: (1.1046, 6.3958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3, -0.0003526, 1.783e-05, -7.944e-06, 2.283e-07),
    8: (-0.45, 0.00177, 6.161e-05, -7.563e-07, 6.326e-07),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-37.237, 1.0, 1.49108),  # 1
        (3.912, 1.3, None),
        (5.985, 1.8, 1.49108),
        (16.103, d4, None),
        (5.165, 2.6, 1.49108),  # 5
        (-72.796, 1.2, None),
        (-12.279, 1.8, 1.49108),
        (-11.056, d8, None),
        (0.0, 18.7, 1.49108),
        (-10.5, 0.7, None),  # 10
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
