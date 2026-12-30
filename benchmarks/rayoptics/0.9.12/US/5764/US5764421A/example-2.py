"""Zoom lens, 8 elements, 28.8 to 48.5 mm, f/4.12 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (17.8654, 8.719, 12.02173),
    2: (11.7716, 4.6207, 22.23196),
    3: (3.7, 1.8759, 33.0686),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.2894e-05, 4.2075e-07, 5.8006e-09),
    11: (0.0, 8.16e-05, 3.552e-08, 3.0962e-09),
    13: (0.0, 1.1498e-05, 2.783e-07, -1.6181e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (84.4521, 1.8, 1.4645),  # 1
        (18.5223, 5.855, None),
        (23.3072, 3.1, 1.84666),
        (29.8295, d4, None),
        (13.9876, 2.319, 1.58313),  # 5
        (138.5307, 0.984, None),
        (0.0, 1.5, None),
        (-16.9663, 0.989, 1.7555),
        (82.1808, 2.2, None),
        (31.7916, 3.595, 1.6779),  # 10
        (-20.6014, 0.5, None),
        (-30.2316, 1.493, 1.788),
        (-23.8231, d13, None),
        (-26.3239, 2.6, 1.7985),
        (-17.357, 3.58, None),  # 15
        (-16.2542, 1.48, 1.816),
        (-1883.4051, d17, None),  # 17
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
