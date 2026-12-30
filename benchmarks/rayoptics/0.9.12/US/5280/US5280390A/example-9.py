"""Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (8.441, 8.761859),
    2: (1.966, 36.282042),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.2759807e-05, 7.2599846e-07, -5.2886433e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-5000.0, 1.4, 1.7725),  # 1
        (11.061, 2.493, None),
        (36.851, 4.274, 1.53172),
        (860.513, 0.2, None),
        (16.692, 2.72, 1.70154),  # 5
        (80.849, 4.749, None),
        (22.976, 3.575, 1.48749),
        (-10.328, 1.37, 1.84666),
        (-15.343, 2.137, None),
        (-22.859, 1.4, 1.49176),  # 10
        (-16.333, d11, None),
        (-19.724, 2.47, 1.80518),
        (-13.453, 3.027, None),
        (-12.053, 1.35, 1.834),
        (-20.523, 1.737, None),  # 15
        (-13.445, 1.4, 1.834),
        (-44.567, d17, None),  # 17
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
