"""Zoom lens, 4 elements, 36.09 to 49.69 mm, f/5.6 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (19.1, 9.856568),
    2: (10.9, 28.68865),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-1.3642, 1.6906e-05, -1.4206e-06),
    4: (10.526, 0.0002662, 0.0),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (33.7, 1.5, 1.583),  # 1
        (10.969, 0.6, None),
        (7.47, 3.0, 1.492),
        (16.55, 4.5, None),
        (-24.889, 5.0, 1.7725),  # 5
        (-12.581, d6, None),
        (-29.124, 2.6, 1.69895),
        (392.085, d8, None),  # 8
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
