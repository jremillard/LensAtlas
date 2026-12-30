"""Zoom lens, 12 elements, 28.985 to 135.274 mm, f/4.52 to 7.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 19.662, 9.973, 39.906566),
    2: (15.972, 9.225, 4.719, 58.016054),
    3: (30.772, 1.114, 1.879, 74.301659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -2.804e-05, -4.9662e-08, -3.6171e-12, -4.78e-13),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (151.997, 2.7, 1.80518),  # 1
        (54.705, 6.65, 1.48749),
        (-284.13, 0.2, None),
        (43.317, 5.0, 1.65844),
        (177.308, d5, None),  # 5
        (251.244, 1.6, 1.7725),
        (15.857, 4.477, None),
        (-70.608, 1.6, 1.72916),
        (28.141, 0.2, None),
        (23.641, 3.45, 1.84666),  # 10
        (-171.788, 0.9, None),
        (-36.722, 1.45, 1.7725),
        (-138.879, d13, None),
        (0.0, 1.0, None),
        (40.925, 2.8, 1.48749),  # 15
        (-51.775, 0.2, None),
        (27.338, 2.8, 1.48749),
        (15871.0, 2.798, None),
        (-39.168, 1.54, 1.80809),
        (-2700.401, d20, None),  # 20
        (35.233, 5.0, 1.51633),
        (-39.501, 6.779, None),
        (-400.0, 1.7, 1.75512),
        (67.142, d24, None),  # 24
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
