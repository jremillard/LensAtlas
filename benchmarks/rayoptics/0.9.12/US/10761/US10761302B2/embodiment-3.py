"""Zoom lens, 17 elements, 25.2 to 294.41 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d14, d22, d25, d30
    1: (2.31, 119.77, 33.03, 7.71, 30.73, 21.766712),
    2: (84.23, 37.85, 5.78, 18.47, 47.22, 21.78249),
    3: (119.34, 2.74, 5.71, 24.15, 41.61, 21.763841),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.0612019, -8.16875e-07, -2.92061e-10, -2.34699e-13),
    16: (-884.476, 1.65051e-06, -1.93458e-10, 0.0),
    25: (-1.11873, 2.86232e-06, -3.33756e-09, 1.54669e-11),
}  # fmt: skip


def rows(d7, d13, d14, d22, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (1329.166, 4.82, 1.9165),  # 1
        (172.812, 16.3, 1.497),
        (-1244.76, 0.44, None),
        (225.197, 9.86, 1.59522),
        (1646.977, 0.44, None),  # 5
        (148.892, 11.14, 1.76385),
        (607.316, d7, None),
        (490.884, 2.92, 1.85135),
        (32.951, 20.49, None),
        (-49.475, 2.04, 1.497),  # 10
        (235.305, 0.44, None),
        (110.81, 6.72, 1.92286),
        (-1012.565, d13, None),
        (0.0, d14, None),
        (56.28, 7.81, 1.85135),  # 15
        (1120.278, 8.73, None),
        (109.248, 2.19, 2.001),
        (46.347, 6.96, 1.43875),
        (-115.679, 3.31, None),
        (51.948, 2.19, 2.001),  # 20
        (29.396, 7.59, 1.618),
        (-116.456, d22, None),
        (-179.212, 3.92, 1.95906),
        (-46.821, 1.75, 1.85135),
        (29.17, d25, None),  # 25
        (76.784, 16.76, 1.59522),
        (-64.198, 2.34, 1.85478),
        (-318.277, 7.42, None),
        (169.309, 12.2, 1.76802),
        (-119.996, d30, None),  # 30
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
