"""Zoom lens, 8 elements, 28.981 to 108.284 mm, f/4.96 to 13.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (13.44, 6.757484),
    2: (5.5, 33.607861),
    3: (1.42, 85.132974),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.668, 0.00014462, 6.61037e-07, 1.17448e-08, -1.23594e-10),
    11: (-52.948, -3.73259e-05, 1.30497e-06, -1.00828e-08, 7.86467e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-20.316, 1.41, 1.804),  # 1
        (1210.168, 0.2, None),
        (37.277, 2.0, 1.58423),
        (78.092, 0.98, None),
        (-107.095, 1.2, 1.804),  # 5
        (35.696, 4.25, 1.48749),
        (-19.642, 0.2, None),
        (27.082, 4.46, 1.497),
        (-15.325, 1.0, None),
        (0.0, d10, None),  # 10
        (-40.229, 2.0, 1.58423),
        (-39.604, 0.2, None),
        (-229.338, 2.3, 1.54814),
        (-34.679, 4.26, None),
        (-10.5, 1.6, 1.741),  # 15
        (-99.999, d16, None),  # 16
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
