"""Zoom lens, 13 elements, 6.96 to 69.46 mm, f/3.15 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d15, d25, d29
    1: (0.5, 18.91, 1.317, 4.809),
    2: (8.317, 8.997, 11.825, 4.215),
    3: (20.5, 0.5, 22.537, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.000149146, -8.87989e-07, -5.13601e-08),
    17: (0.0, -3.15e-05, -4.58569e-08, 0.0),
    23: (0.0, 0.000446785, 1.40889e-06, 4.48084e-08),
    26: (0.0, 2.40604e-06, -5.06963e-06, 0.0),
    27: (0.0, 0.000104466, -9.30455e-06, 9.73798e-08),
}  # fmt: skip


def rows(d6, d15, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (33.899, 0.8, 1.85186),  # 1
        (20.261, 0.2, None),
        (20.032, 3.366, 1.48814),
        (309.749, 0.2, None),
        (27.184, 2.413, 1.67536),  # 5
        (163.505, d6, None),
        (71.444, 0.8, 1.883),
        (6.787, 4.32, None),
        (-9.209, 0.7, 1.71589),
        (27.21, 0.327, None),  # 10
        (24.549, 1.771, 1.82631),
        (-18.473, 0.1, None),
        (0.0, 4.25, 1.84666),
        (0.0, 4.25, 1.84666),
        (0.0, d15, None),  # 15
        (0.0, 0.5, None),
        (8.158, 3.667, 1.54801),
        (47.265, 2.653, None),
        (8.903, 3.561, 1.4875),
        (-7.424, 1.548, 1.84666),  # 20
        (-3644.58, 1.387, None),
        (-18.273, 3.564, 1.86658),
        (18.035, 0.732, None),
        (11.675, 4.0, 1.79183),
        (-468.946, d25, None),  # 25
        (42.384, 2.698, 1.4875),
        (-11.471, 0.47, None),
        (-11.287, 2.682, 1.85839),
        (-20.905, d29, None),
        (0.0, 1.357, 1.516),  # 30
        (0.0, 1.0, None),  # 31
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
