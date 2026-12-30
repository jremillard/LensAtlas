"""Zoom lens, 11 elements, 6.5 to 61 mm, f/3.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (0.9, 15.40831, 5.02154, 6.51775, 4.209442),
    2: (10.93565, 5.37266, 1.42306, 10.11623, 4.209344),
    3: (13.96348, 2.34483, 8.06457, 3.47472, 4.209325),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.5192, 5.42353e-06, 3.74245e-09, 0.0),
    7: (-0.7463, 0.000370121, 8.82513e-06, 6.13778e-10),
    13: (-0.8679, 0.000100826, 1.60307e-05, -9.8908e-07),
    22: (0.0, -8.66901e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (25.9603, 1.4, 1.94595),  # 1
        (21.0289, 6.1, 1.49782),
        (327.6951, 0.1, None),
        (17.2279, 4.7, 1.49782),
        (129.9432, d5, None),  # 5
        (-2681.7744, 1.0, 1.85049),
        (4.9916, 2.2, None),
        (-38.8019, 1.0, 1.883),
        (11.1696, 0.9, None),
        (11.6255, 1.6, 1.94595),  # 10
        (92.2561, d11, None),
        (0.0, 0.5, None),
        (5.3318, 2.1, 1.51633),
        (41.82, 0.1, None),
        (12.6924, 1.0, 1.83481),  # 15
        (5.7137, 0.8, None),
        (-114.0651, 2.0, 1.456),
        (-12.1743, 0.0, None),
        (0.0, d19, None),
        (9.288, 1.0, 2.00069),  # 20
        (6.4169, 3.5, 1.456),
        (-19.3341, d22, None),
        (0.0, 1.6, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
