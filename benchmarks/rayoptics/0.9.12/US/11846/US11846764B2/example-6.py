"""Zoom lens, 16 elements, 33.614 to 64.073 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d10, d21, d24
    1: (2.112, 17.522, 29.2, 3.543, 17.708),
    2: (21.525, 10.32, 15.578, 5.381, 17.28),
    3: (36.529, 4.401, 1.745, 6.828, 20.582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.5975e-06, 1.6347e-09, -4.1326e-14, -1.8335e-15),
    12: (0.0, 2.3178e-06, 3.2314e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d10, d21, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (104.086, 9.346, 1.62041),  # 1
        (-1693.448, d2, None),
        (2111.147, 2.101, 1.744),
        (35.047, 10.022, None),
        (-169.569, 1.851, 1.68893),  # 5
        (35.546, 5.457, 2.001),
        (108.511, d7, None),
        (1000.462, 1.851, 1.48749),
        (53.365, 5.146, 1.84666),
        (-1791.416, d10, None),  # 10
        (217.282, 4.583, 1.58313),
        (-89.438, 4.054, None),
        (0.0, 5.568, None),
        (-70.15, 1.969, 1.68893),
        (124.707, 7.654, 1.497),  # 15
        (-64.074, 0.197, None),
        (184.397, 7.095, 1.59282),
        (-62.571, 0.197, None),
        (168.047, 1.969, 1.68893),
        (32.579, 12.419, 1.59282),  # 20
        (-69.651, d21, None),
        (952.736, 3.421, 1.84666),
        (-68.791, 1.195, 1.68893),
        (28.192, d24, None),
        (48.893, 6.964, 2.001),  # 25
        (-63.709, 2.284, None),
        (-54.418, 1.576, 1.72825),
        (83.512, 22.823, None),  # 28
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
