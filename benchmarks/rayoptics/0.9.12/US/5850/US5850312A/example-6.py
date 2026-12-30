"""Zoom lens, 5 elements, 29 to 67.7 mm, f/4.69 to 8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (2.3, 11.84, 6.44374),
    2: (1.9, 5.87, 22.710513),
    3: (3.2, 2.44, 44.505991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.4151e-06, 6.8851e-07, -4.8859e-09, 0.0),
    3: (40.0051, -0.00013598, -2.1459e-06, 1.6093e-08, -2.4295e-10),
    5: (0.0, 1.3462e-05, 2.4192e-07, -7.5276e-10, 0.0),
    8: (-6.3465, -0.00013278, -3.7666e-07, 1.3005e-08, -1.5651e-10),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-19.041, 2.0, 1.49241),  # 1
        (-20.148, d2, None),
        (-96.773, 5.85, 1.7552),
        (47.554, 7.39, 1.58913),
        (-11.445, 1.0, None),  # 5
        (0.0, d6, None),
        (-37.285, 2.4, 1.6398),
        (-21.383, 4.58, None),
        (-10.774, 1.8, 1.7865),
        (-75.132, d10, None),  # 10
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
