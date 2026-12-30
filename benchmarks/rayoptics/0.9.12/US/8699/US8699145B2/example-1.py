"""Zoom lens, 7 elements, 4.749 to 13.295 mm, f/2.884 to 5.102. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d9, d14
    1: (1.1, 8.74, 2.3),
    2: (2.96, 3.133, 6.047),
    3: (1.096, 1.395, 9.649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (20.52143, 0.0001015143, -8.811005e-07, 5.565668e-09, 1.531546e-11, 0.0, 0.0, 0.0),
    6: (-29.69296, -0.001196055, -0.0001145242, -4.614369e-07, 9.151571e-07, 6.500939e-08, -4.931845e-09, 0.0),
    7: (85.91779, -0.002298692, -8.216639e-05, 7.023846e-06, 1.487953e-06, 0.0, 0.0, 0.0),
    11: (-0.7684345, 0.001644499, -1.12299e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-2.465631, -0.0001769724, -1.065986e-06, -3.277189e-06, -4.556242e-06, 0.0, 0.0, 0.0),
    14: (0.8896107, 0.002327823, 0.0004309453, -4.552548e-05, 5.360653e-06, 8.138525e-06, 9.316258e-07, -1.176982e-06),
    15: (-194.2805, -0.001715586, 0.0004349233, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (-97.32677, -0.002453875, 0.0004255372, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (45.478, 1.8, 1.7433),  # 1
        (-55.52, 0.8, 1.6968),
        (13.137, 1.5, None),
        (0.0, 7.5, 1.713),
        (0.0, d5, None),  # 5
        (18.503, 1.15, 1.585),
        (-27.875, 0.46, None),
        (-5.468, 0.58, 1.48749),
        (14.153, d9, None),
        (0.0, 0.13, None),  # 10
        (2.989, 1.84, 1.497),
        (-11.138, 0.06, None),
        (6.568, 0.6, 1.6142),
        (3.25, d14, None),
        (-15.306, 0.8, 1.585),  # 15
        (-11.984, 0.37, None),
        (0.0, 0.368, 1.51633),
        (0.0, 5.1642, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
