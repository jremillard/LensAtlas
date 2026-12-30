"""Zoom lens, 3 elements, 1.7 to 3.2 mm, f/3.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.085  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (3.291, 0.8, 1.300577),
    2: (1.655, 1.465, 1.300044),
    3: (0.8, 2.125, 1.300136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0017282, -0.0012098, -8.6144e-05, 9.4067e-06),
    2: (0.0, 0.00025673, 0.019207, -0.0064417, 0.0),
    3: (0.0, -0.002065, -0.027673, 0.023767, 0.0),
    6: (0.0, -0.076423, 0.40252, -0.59172, 0.0),
    7: (-0.42704, 0.014827, 0.10521, -0.069664, 0.0),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-11.843, 0.8, 1.522),  # 1
        (2.0, d2, None),
        (2.298, 1.741, 1.84666),
        (1.6, 0.168, None),
        (0.0, 0.1, None),  # 5
        (1.6, 1.4, 1.58913),
        (-2.488, d7, None),
        (0.0, 0.8, 1.5168),
        (0.0, d9, None),  # 9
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
