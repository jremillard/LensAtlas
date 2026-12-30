"""Zoom lens, 5 elements, 10 to 17 mm, f/4.4 to 7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d10, d12
    1: (8.474, 1.41, 9.267, 1.157707),
    2: (5.097, 3.573, 10.481, 1.156827),
    3: (1.794, 3.154, 14.232, 1.155373),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.00026966, 7.3706e-06, 8.6099e-08),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (202.6193, 1.0, 1.6968),  # 1
        (9.4339, 8.1336, None),
        (0.0, d3, None),
        (25.2296, 2.6, 1.717),
        (-16.0963, 0.2, None),  # 5
        (9.1424, 4.5103, 1.56732),
        (-13.9626, 2.3442, 1.84666),
        (8.7361, d8, None),
        (57.3327, 1.9, 1.51633),
        (-26.34, d10, None),  # 10
        (0.0, 0.6, 1.51633),
        (0.0, d12, None),  # 12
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
