"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.81 to 6.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26, d34
    1: (1.3, 19.4755, 4.2432, 3.457, 0.508366),
    2: (11.6908, 8.8546, 2.3898, 19.1096, 0.517721),
    3: (27.46, 3.6639, 1.3331, 34.1494, 0.533348),
    4: (32.4547, 1.3, 0.8, 41.8788, 0.547655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.559, 2.0089e-05, -1.0456e-08, 1.828e-09, -1.5326e-11),
    21: (-1.3038, -0.00016898, -1.3338e-06, 4.2693e-10, -8.0522e-11),
    23: (-0.938, 0.00012468, 4.1609e-07, -9.5581e-09, 7.335e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (71.1707, 1.2, 1.84666),  # 1
        (44.9397, 4.51, 1.497),
        (-223.0288, 0.5, None),
        (47.2799, 2.74, 1.64),
        (143.0742, d5, None),  # 5
        (540.3096, 1.0, 1.80139),
        (12.1138, 3.25, None),
        (-43.2307, 0.85, 1.7725),
        (24.0563, 0.1, None),
        (20.9512, 3.29, 1.84666),  # 10
        (-27.8419, 0.45, None),
        (-21.1048, 0.85, 1.741),
        (91.2436, d13, None),
        (0.0, 0.5, None),
        (16.2326, 2.39, 1.603),  # 15
        (-43.8267, 0.1, None),
        (19.1663, 2.52, 1.497),
        (-21.0122, 1.82, 1.883),
        (32.7971, 1.86, None),
        (-9.0388, 1.0, 1.8061),  # 20
        (-11.6361, d21, None),
        (23.639, 2.75, 1.61881),
        (-19.2325, 0.53, None),
        (19.8235, 3.32, 1.603),
        (-20.048, 1.36, 1.7725),  # 25
        (13.4859, d26, None),
        (37.1724, 2.18, 1.497),
        (275.1742, 8.53, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),  # 30
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
        (0.0, d34, None),  # 34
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
