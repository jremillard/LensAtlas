"""Zoom lens, 10 elements, 39.34207 to 154.3565 mm, f/4.93 to 12.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d13, d18
    1: (3.4232, 0.5, 14.49499, 8.38971),
    2: (12.58945, 0.5, 7.46666, 29.23621),
    3: (16.38676, 0.5, 3.29506, 71.59514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.7229, 4.2016e-05, -6.4534e-10, 5.4085e-11, 5.8453e-11),
    14: (-10.9706, -8.7105e-05, 2.7106e-06, -1.6444e-08, 1.2744e-10),
}  # fmt: skip


def rows(d4, d12, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-44.565, 1.5, 1.84666),  # 1
        (-66.0577, 0.15, None),
        (24.1165, 3.8, 1.497),
        (-237.8975, d4, None),
        (-20.795, 1.45, 1.834),  # 5
        (11.1186, 3.55, 1.72825),
        (160.8286, 0.12, None),
        (19.6614, 3.6336, 1.80809),
        (15.0183, 3.0, 1.51742),
        (-64.0395, 0.15, None),  # 10
        (32.3241, 2.45, 1.51633),
        (-19.3761, d12, None),
        (0.0, d13, None),
        (-18.9165, 0.15, 1.52288),
        (-26.9708, 2.3, 1.80809),  # 15
        (-17.9565, 3.2228, None),
        (-9.7, 1.6, 1.72916),
        (-59.2171, d18, None),  # 18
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
