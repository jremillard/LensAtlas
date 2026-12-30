"""Zoom lens for compact cameras, 3 elements, 26.06 to 49.59 mm, f/11.24 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (4.07, 38.52944),
    2: (6.9, 20.7043),
    3: (10.0, 10.36659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.00036, 3.49e-05, -2.67e-05, 6.04e-06, -4.5e-07, 0.0),
    6: (-0.607, -5.22e-05, -1.9e-06, 9.2e-08, -2.81e-09, 4.15e-11, -2.38e-13),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (25.05, 1.0, 1.59),  # 1
        (19.2308, 1.3, None),
        (0.0, 3.76, None),
        (-58.15, 3.0, 1.713),
        (-9.4, d5, None),  # 5
        (-10.4167, 2.0, 1.535),
        (-433.42, d7, None),  # 7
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
