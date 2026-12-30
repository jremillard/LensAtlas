"""Zoom lens, 12 elements, 4.7 to 14.5 mm, f/3.47 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.6, 13.29, 2.18, 3.1, 1.022851),
    2: (6.63, 3.96, 2.67, 8.54, 1.056365),
    3: (15.53, 1.09, 12.04, 3.24, 1.20209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 2.422e-05, -5.047e-08, 4.064e-10, -5.999e-12, 3.623e-14),
    16: (0.0, -0.007149, -0.0009739, 2.329e-05, -1e-05, 0.0),
    17: (0.0, -0.003853, -0.0008762, 5.384e-05, 0.0, 0.0),
    18: (0.0, -0.0006093, 3.127e-05, -1.646e-06, 0.0, 0.0),
    19: (0.0, -0.0006924, 1.865e-05, -8.754e-07, -8.9e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (15.317, 0.9, 1.75211),  # 1
        (12.345, 0.01, 1.514),
        (12.345, 3.78, 1.495997),
        (-95.512, d4, None),
        (-80.98, 0.7, 1.903658),  # 5
        (5.553, 2.59, None),
        (-26.327, 0.55, 1.487489),
        (6.442, 0.01, 1.514),
        (6.442, 1.61, 1.92286),
        (19.596, d10, None),  # 10
        (0.0, 0.5, None),
        (4.206, 4.63, 1.60625),
        (-4.985, 0.01, 1.514),
        (-4.985, 0.5, 1.903658),
        (48.607, 0.5, None),  # 15
        (6.62, 1.02, 1.607),
        (6.369, d17, None),
        (17.653, 2.22, 1.53048),
        (-34.576, d19, None),
        (0.0, 1.5, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
print(json.dumps(out))
