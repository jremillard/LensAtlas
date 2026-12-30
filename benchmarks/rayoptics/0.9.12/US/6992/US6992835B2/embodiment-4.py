"""Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 4.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d17
    1: (13.515, 5.5, 0.995592),
    2: (5.431, 9.232, 1.000116),
    3: (0.6, 15.552, 1.004838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000417851, -7.85782e-06, 3.88494e-07, -2.33268e-08),
    7: (0.0, -0.000278892, -1.10032e-05, 1.35004e-06, 9.50839e-08),
    8: (0.0, 0.000488995, -1.34588e-05, 2.55035e-06, 1.91537e-07),
    12: (0.0, -0.000810182, 5.23066e-05, -3.71469e-06, 1.06517e-07),
}  # fmt: skip


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (52.508, 0.55, 1.835),  # 1
        (6.004, 1.9, None),
        (-174.302, 1.0, 1.5247),
        (26.429, 0.693, None),
        (18.281, 1.608, 1.84666),  # 5
        (-116.979, d6, None),
        (6.711, 2.279, 1.5247),
        (-25.957, 0.1, None),
        (5.875, 1.771, 1.7725),
        (-7.713, 0.5, 1.68893),  # 10
        (3.361, d11, None),
        (38.438, 2.0, 1.5247),
        (-10.974, 1.3, None),
        (0.0, 0.7, 1.5168),
        (0.0, 0.6, None),  # 15
        (0.0, 0.5, 1.56883),
        (0.0, d17, None),  # 17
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
