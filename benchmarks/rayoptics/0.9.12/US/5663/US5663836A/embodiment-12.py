"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (29.964, 40.0),
    2: (13.528, 53.5),
    3: (3.163, 74.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.0799e-06, 9.5516e-09, -3.933e-12, 0.0),
    2: (-0.372, -8.6532e-06, -8.7852e-09, -1.4244e-10, 0.0),
    6: (0.0, -9.08394e-06, -6.6957e-08, 8.6781e-10, -5.2146e-12),
    11: (-0.1382, -8.5415e-05, -4.2285e-07, -7.2431e-09, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (64.986, 1.8, 1.7859),  # 1
        (13.687, 6.6, None),
        (21.684, 4.1, 1.80518),
        (35.749, d4, None),
        (0.0, 1.0, None),  # 5
        (13.249, 9.46, 1.497),
        (-81.062, 1.08, None),
        (-60.268, 1.8, 1.7552),
        (87.061, 2.99, 1.64),
        (-63.052, 1.94, None),  # 10
        (-33.445, 1.8, 1.6935),
        (-94.432, d12, None),  # 12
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
