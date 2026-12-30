"""Zoom lens, 12 elements, 7.01 to 42.04 mm, f/3.1 to 4.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d12, d14, d24, d27
    1: (0.6, 10.34, 14.11, 12.69, 4.59),
    2: (6.72, 4.22, 4.62, 20.48, 6.28),
    3: (10.65, 0.3, 1.8, 25.17, 4.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.375709, -6.87536e-07, -2.74594e-07, -3.34517e-09, 5.46744e-11),
    17: (-0.319546, -3.44312e-05, -5.38007e-07, 3.09698e-09, 0.0),
    23: (-1.71905, -3.34666e-05, 2.77369e-06, -2.66243e-07, 9.10758e-09),
    25: (-0.0990052, 1.19499e-05, 3.10778e-07, -6.88274e-09, 7.59089e-11),
}  # fmt: skip


def rows(d6, d12, d14, d24, d27):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (40.005, 1.2, 1.84666),
        (21.097, 4.57, 1.59201),
        (-1426.25, 0.05, None),
        (21.443, 3.07, 1.7725),  # 5
        (100.957, d6, None),
        (123.947, 0.7, 1.883),
        (8.597, 3.15, None),
        (-14.986, 0.55, 1.883),
        (28.647, 0.67, None),  # 10
        (24.004, 2.23, 2.14352),
        (-128.21, d12, None),
        (0.0, 8.5, 1.834),
        (0.0, d14, None),
        (0.0, 0.75, None),  # 15
        (0.0, -0.75, None),
        (7.916, 2.91, 1.6935),
        (-90.395, 0.57, None),
        (0.0, 0.59, None),
        (-237.2, 0.7, 1.8061),  # 20
        (7.398, 1.52, None),
        (0.0, 2.25, None),
        (14.747, 2.11, 1.497),
        (-24.75, d24, None),
        (18.8, 4.0, 1.6935),  # 25
        (-18.431, 0.6, 1.76182),
        (694.626, d27, None),
        (115.0, 0.81, 1.51633),
        (0.0, 0.0, None),
        (0.0, 0.4, None),  # 30
        (0.0, 0.5, 1.49831),
        (0.0, 1.11, None),  # 32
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
