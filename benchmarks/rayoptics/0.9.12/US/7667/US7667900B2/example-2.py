"""Zoom lens, 5 elements, 6.4 to 18.2 mm, f/3.1 to 5.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (10.79155, 8.52883, 0.914392),
    2: (4.10717, 12.41792, 0.914164),
    3: (0.42805, 18.50519, 0.913633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0434, -0.00081229, -3.1846e-05, 5.4833e-07, -9.9535e-08),
    5: (-0.6219, 5.4462e-05, 2.7539e-05, 0.0, 0.0),
    6: (0.0, 0.0029443, -0.0001141, 3.2302e-06, 0.0),
    10: (2.5947, -0.00014095, 9.7596e-05, 1e-14, 1e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-469.4821, 1.0, 1.8061),  # 1
        (4.8392, 1.8, None),
        (8.9995, 1.6, 1.80809),
        (27.5683, d4, None),
        (4.0126, 2.0, 1.6935),  # 5
        (-12.4122, 0.1, None),
        (20.7298, 0.8, 2.0033),
        (3.6444, 0.8, None),
        (-21.3325, 1.2, 1.58332),
        (-6.1453, d10, None),  # 10
        (0.0, 0.76, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
