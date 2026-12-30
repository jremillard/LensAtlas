"""Zoom lens, 6 elements, 36.03 to 68.45 mm, f/3.9 to 7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.94, 10.05514),
    2: (7.73, 22.49748),
    3: (4.7, 39.50869),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.62371, -0.0001158, -8.6652e-07, 0.0),
    3: (1.101, 7.587e-05, 8.438e-07, 0.0),
    8: (0.0, 7.3028e-05, 7.0097e-08, 6.5497e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (38.14, 1.5, 1.583),  # 1
        (30.109, 2.0, None),
        (-12.451, 1.5, 1.583),
        (-13.136, 3.0, None),
        (42.264, 0.8, 1.62004),  # 5
        (16.188, 3.0, 1.48749),
        (-13.42, d7, None),
        (-40.381, 2.86, 1.583),
        (-22.74, 4.46, None),
        (-9.897, 1.2, 1.713),  # 10
        (-53.394, d11, None),  # 11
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
