"""Zoom lens, 19 elements, 4.45 to 173.79 mm, f/1.65 to 4.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d16, d17, d27, d30, d33
    1: (0.65, 47.8, 9.25, 2.59, 2.91, 5.394069),
    2: (38.37, 10.08, 2.0, 9.35, 3.4, 5.39984),
    3: (46.65, 1.8, 1.4, 2.59, 10.76, 5.419865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.550019, 2.40822e-05, 2.87928e-07, -9.88549e-10, 5.23254e-12),
    21: (0.0, 0.000109841, 2.10729e-07, -3.80546e-09, 9.76502e-12),
}  # fmt: skip


def rows(d8, d16, d17, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (80.826, 1.51, 1.804),  # 1
        (35.94, 6.51, 1.497),
        (343.944, 0.15, None),
        (133.151, 5.8, 1.497),
        (-57.561, 1.33, 1.6968),  # 5
        (-295.923, 0.15, None),
        (41.222, 5.34, 1.497),
        (-292.545, d8, None),
        (72.06, 0.74, 1.804),
        (8.646, 3.4, None),  # 10
        (775.627, 0.54, 1.804),
        (14.069, 2.97, None),
        (-18.139, 0.52, 1.6968),
        (287.172, 0.1, None),
        (27.798, 2.88, 1.85478),  # 15
        (-30.353, d16, None),
        (0.0, d17, None),
        (14.558, 6.08, 1.497),
        (98.73, 2.29, None),
        (14.043, 4.5, 1.58313),  # 20
        (406.552, 0.57, None),
        (-141.431, 0.6, 1.74951),
        (9.556, 3.71, 1.497),
        (162.706, 0.15, None),
        (22.614, 3.97, 1.497),  # 25
        (-9.625, 0.5, 1.6968),
        (-21.567, d27, None),
        (225.92, 1.16, 1.95906),
        (-14.988, 0.5, 1.91082),
        (8.11, d30, None),  # 30
        (10.728, 4.33, 1.60311),
        (-9.0, 0.5, 1.84666),
        (-15.486, d33, None),  # 33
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
