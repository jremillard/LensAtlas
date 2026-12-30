"""Zoom lens, 8 elements, 28.8 to 72.368 mm, f/4.77 to 10.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (2.58, 7.67, 6.75),
    2: (5.97, 4.22, 17.2),
    3: (10.6, 1.1, 36.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.309, -0.000306283, 8.10602e-06, -1.11498e-06, 5.4238e-08),
    12: (1.461, 0.00023081, 2.2547e-06, -2.6811e-08, 4.9021e-10),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.441, 2.63, 1.72),  # 1
        (36.685, 1.13, None),
        (44.386, 1.0, 1.84666),
        (16.762, d4, None),
        (0.0, 0.64, None),  # 5
        (-10.483, 1.42, 1.755),
        (-30.452, 0.17, None),
        (19.991, 2.39, 1.48749),
        (-20.011, 0.37, None),
        (-79.42, 2.86, 1.56384),  # 10
        (-11.208, d11, None),
        (-13.855, 0.3, 1.52288),
        (-15.77, 2.37, 1.71736),
        (-12.424, 1.59, None),
        (-9.79, 1.29, 1.72916),  # 15
        (-142.861, d16, None),  # 16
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
