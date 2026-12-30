"""Zoom lens, 7 elements, 21.86 to 55.9 mm, f/5 to 10.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (8.52, 3.783805),
    2: (4.77, 14.30236),
    3: (2.4, 31.296165),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (16.5048, -0.000220445, -8.10618e-06, 9.5618e-08, -3.12273e-09, 0.0),
    4: (80.1022, 0.000132017, -6.50464e-06, 2.63037e-07, -5.15944e-09, 0.0),
    10: (-569.095, 0.000155268, -1.2014e-06, 2.26858e-07, -5.54126e-09, 6.49605e-11),
    11: (-3880.48, 0.000180721, -1.18591e-05, 5.38049e-07, -1.15741e-08, 1.17495e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-50.0, 0.8, 1.84666),  # 1
        (-73.7, 0.2, None),
        (31.6, 1.2, 1.583),
        (52.6, 2.85, None),
        (-25.794, 0.6, 1.834),  # 5
        (14.032, 2.61, 1.48749),
        (-14.032, 0.2, None),
        (39.115, 2.08, 1.54072),
        (-9.628, d9, None),
        (132.0, 1.7, 1.583),  # 10
        (122.0, 5.37, None),
        (-7.72, 0.8, 1.7725),
        (-32.083, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
