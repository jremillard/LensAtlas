"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (2.0, 8.3, 24.215, 7.342426),
    2: (18.0, 6.072, 10.993, 37.799816),
    3: (37.0, 1.156, 2.5, 73.218452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -8.7731e-07, 4.1058e-09, -6.665e-11, 3.3563e-13, -6.9904e-16),
    5: (0.0, 1.8292e-05, 3.2136e-08, 4.0496e-11, -8.9038e-13, -2.7882e-15),
    8: (0.0, 3.3547e-05, 4.4905e-08, 2.3663e-09, -1.1858e-11, -2.7406e-14),
    15: (0.0, 6.488e-06, 4.6968e-07, -1.6718e-08, 2.3128e-10, -2.3623e-14),
    17: (0.0, 3.6354e-06, -9.6702e-08, 4.4527e-09, -2.3713e-11, -6.6305e-15),
    18: (0.0, -1.8864e-05, -1.2379e-07, 2.154e-09, 7.663e-12, -1.3383e-13),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.044, 2.0, 1.84666),  # 1
        (24.268, 0.5, None),
        (27.548, 5.0, 1.5168),
        (595.249, d4, None),
        (-53.559, 1.5, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.6, 1.78472),
        (112.354, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.2, None),  # 10
        (0.0, 0.5, None),
        (23.17, 1.735, 1.84666),
        (14.086, 0.3, None),
        (14.529, 4.7, 1.51728),
        (-20.959, 0.2, None),  # 15
        (0.0, d16, None),
        (-73.362, 4.4, 1.84666),
        (-25.0, 3.3, None),
        (-14.037, 1.302, 1.744),
        (137.571, d20, None),  # 20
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
