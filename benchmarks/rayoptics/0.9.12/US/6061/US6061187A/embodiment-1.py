"""Zoom lens, 11 elements, 39.5 to 172.968 mm, f/4.6 to 12.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d21
    1: (2.85, 15.2224, 8.221),
    2: (14.6832, 2.61, 90.979),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-6.22786492, -8.906054653676e-05, 3.827149165004e-07, -1.618405591476e-09),
    17: (-28.72078151, -7.320275643305e-05, 4.13601870749e-07, -2.053958451616e-09),
}  # fmt: skip


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-29.623, 1.0, 1.834),  # 1
        (-2795.089, 0.1, None),
        (89.124, 4.0, 1.51823),
        (-27.409, 0.1, None),
        (28.959, 3.11, 1.48749),  # 5
        (-1460.752, d6, None),
        (-22.762, 2.5, 1.835),
        (13.704, 3.5, 1.72825),
        (-36.18, 1.21, None),
        (0.0, 1.14, None),  # 10
        (83.181, 6.6, 1.5168),
        (-12.556, 0.95, 1.84666),
        (-26.233, 0.1, None),
        (-316.242, 2.98, 1.58913),
        (-19.836, 1.2, None),  # 15
        (0.0, d16, None),
        (-36.587, 3.47, 1.81474),
        (-12.665, 1.0, 1.48749),
        (56.027, 4.55, None),
        (-13.575, 1.2, 1.8042),  # 20
        (-49.06, d21, None),  # 21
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
print(json.dumps(out))
