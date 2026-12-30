"""Zoom lens, 5 elements, 36.2 to 101.5 mm, f/4.6 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d11
    1: (10.23, 1.42, 16.66, 6.537892),
    2: (10.1, 1.56, 6.79, 32.878538),
    3: (9.92, 1.73, 2.06, 68.196335),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.54915e-05, -2.37724e-07, 3.0728e-10, -1.0668e-11),
    3: (0.0, -1.65774e-05, -1.38823e-07, 0.0, 0.0),
    9: (0.0, -2.58518e-05, -1.72514e-07, 6.63195e-10, -7.0204e-12),
}  # fmt: skip


def rows(d2, d4, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (18.582, 1.5, 1.7725),  # 1
        (15.811, d2, None),
        (33.582, 1.5, 1.8061),
        (18.105, d4, None),
        (21.679, 5.0, 1.497),  # 5
        (-14.535, 1.0, None),
        (0.0, d7, None),
        (-63.081, 3.2, 1.58144),
        (-25.42, 4.68, None),
        (-12.95, 1.7, 1.6968),  # 10
        (-985.684, d11, None),  # 11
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
