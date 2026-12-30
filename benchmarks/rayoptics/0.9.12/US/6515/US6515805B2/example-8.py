"""Zoom lens, 3 elements, 2 to 5.9 mm, f/3 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.1  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (10.798, 1.555, 0.2988001),
    2: (3.063, 2.553, 0.2986182),
    3: (0.7, 3.431, 0.2984549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0044973, -0.00026168, 5.924e-06, -2.9627e-08),
    2: (0.0, 0.0041154, -0.0002947, -5.4518e-06, 5.5793e-07),
    4: (0.0, -0.005668, -0.0040373, 0.0012631, -0.0003307),
    5: (0.0, 0.077193, -0.39785, 1.4503, -1.9088),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-9.035, 1.0, 1.522),  # 1
        (8.151, d2, None),
        (0.0, 0.1, None),
        (2.08, 3.748, 1.51728),
        (-34.196, d5, None),  # 5
        (0.0, 1.0, 1.5168),
        (0.0, d7, None),  # 7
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
