"""Zoom lens, 5 elements, 39.18 to 102 mm, f/4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (6.02, 19.47, 9.814688),
    2: (14.61, 10.86, 31.985692),
    3: (18.67, 6.8, 54.139185),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -7.11362e-06, -9.03742e-09, 8.08607e-11),
    3: (0.0, -1.43103e-07, 5.65142e-09, -1.55623e-10),
    5: (0.0, -0.000179668, -3.83094e-07, -4.81017e-08),
    7: (0.0, -3.764e-05, 4.51396e-08, -4.16492e-09),
    9: (0.0, -1.68616e-05, -9.00082e-09, 3.641e-11),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-90.351, 1.5, 1.58547),  # 1
        (85.274, 1.68, None),
        (20.648, 6.0, 1.49176),
        (-111.98, d4, None),
        (-18.874, 1.5, 1.801),  # 5
        (-58.058, 5.5, 1.65844),
        (-11.42, d7, None),
        (-18.548, 1.5, 1.72916),
        (-1921.916, d9, None),  # 9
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
