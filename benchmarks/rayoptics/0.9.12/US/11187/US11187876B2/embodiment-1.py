"""Zoom lens, 25 elements, 26 to 249.99 mm, f/2.74 to 3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 486.1  # nm
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20, d23, d28
    1: (0.99, 54.15, 0.91, 5.99),
    2: (34.04, 4.53, 18.11, 5.35),
    3: (51.84, 2.01, 0.97, 7.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-15.1267, -6.49448e-07, 2.35413e-10, -9.02147e-14, 2.62134e-17, -3.74536e-21),
    20: (37.202, -9.8302e-06, -4.9586e-09, -2.35672e-11, 5.83243e-14, -2.06036e-16),
    24: (-1.45023, -1.99598e-06, 6.26743e-10, 8.22589e-13, -4.34519e-15, 5.0115e-18),
}  # fmt: skip


def rows(d13, d20, d23, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-167.132, 2.8, 1.74951),  # 1
        (151.086, 1.6, None),
        (154.019, 5.33, 1.95906),
        (330.708, 3.62, None),
        (594.579, 11.14, 1.60311),  # 5
        (-138.092, 8.88, None),
        (154.488, 2.5, 1.84666),
        (80.966, 9.3, 1.43875),
        (496.359, 6.12, None),
        (126.6, 10.01, 1.43387),  # 10
        (-265.687, 0.2, None),
        (67.442, 9.49, 1.59522),
        (335.462, d13, None),
        (155.823, 0.95, 1.755),
        (17.668, 7.56, None),  # 15
        (-31.693, 0.75, 1.497),
        (73.352, 5.8, 1.8),
        (-25.439, 0.94, None),
        (-21.645, 1.2, 1.76385),
        (-261.202, d20, None),  # 20
        (-67.686, 4.15, 1.8081),
        (-32.336, 1.1, 1.90525),
        (-141.104, d23, None),
        (76.972, 7.29, 1.64),
        (-59.614, 0.19, None),  # 25
        (60.585, 1.1, 1.85478),
        (37.997, 5.41, 1.48749),
        (190.983, d28, None),
        (0.0, 2.07, None),
        (-27250.42, 4.98, 1.48749),  # 30
        (-49.195, 1.2, 2.001),
        (156.424, 0.69, None),
        (93.126, 5.55, 1.72825),
        (-84.236, 43.77, None),
        (73.828, 7.0, 1.43875),  # 35
        (-63.688, 0.95, None),
        (52.065, 8.49, 1.8081),
        (-51.533, 0.9, 1.95375),
        (45.461, 5.0, None),
        (46.48, 8.76, 1.48749),  # 40
        (-32.543, 1.0, 2.001),
        (53.732, 1.36, None),
        (43.575, 7.72, 1.62004),
        (-80.833, 43.38, None),  # 44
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
