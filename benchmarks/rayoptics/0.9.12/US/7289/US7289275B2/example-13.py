"""Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.52 to 5.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (19.84, 3.0, 4.99, 0.500249),
    2: (5.11, 14.28, 4.58, 0.520146),
    3: (1.8, 26.27, 3.48, 0.520843),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.55604, 0.000915097, -5.65375e-08, 7.02344e-09, 2.63734e-10),
    8: (-0.286351, 0.000103856, 4.26746e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (27.781, 1.8, 1.882997),  # 1
        (5.112, 2.87, None),
        (9.459, 1.75, 1.92286),
        (16.081, d4, None),
        (0.0, 0.4, None),  # 5
        (12.693, 1.5, 1.693501),
        (748.56, 0.1, None),
        (6.188, 2.25, 1.696797),
        (-17.856, 1.6, 1.901355),
        (5.062, 0.9, None),  # 10
        (24.749, 1.3, 1.719995),
        (-17.554, d12, None),
        (20.052, 1.6, 1.48749),
        (-32.668, d14, None),
        (0.0, 1.0, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
