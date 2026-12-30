"""Zoom lens, 18 elements, 8.76 to 127.38 mm, f/2.88 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.44  # no value depends on it

POSITIONS = {  # d7, d15, d16, d25, d28
    1: (0.72, 35.84, 14.36, 3.14, 16.45),
    2: (24.55, 12.01, 0.7, 16.56, 16.69),
    3: (34.76, 1.8, 0.7, 16.26, 16.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (26781.9, 8.01158e-05, -2.29086e-06, 1.1297e-08),
    11: (16.3872, 2.03794e-05, -2.52446e-06, 1.14776e-08),
    17: (-0.236021, -1.27121e-05, -1.17494e-08, -8.03485e-11),
    18: (-46.2882, 6.13863e-06, -1.72511e-09, -1.94674e-11),
}  # fmt: skip


def rows(d7, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (214.09, 1.47, 1.9165),  # 1
        (40.748, 6.31, 1.43875),
        (-189.371, 0.17, None),
        (92.942, 1.78, 1.76385),
        (196.508, 0.17, None),  # 5
        (41.556, 4.6, 1.76385),
        (5650.182, d7, None),
        (-3933.506, 0.82, 1.83481),
        (11.758, 4.18, None),
        (1462.054, 0.62, 1.58313),  # 10
        (44.234, 3.4, None),
        (-13.983, 0.62, 1.437),
        (-156.68, 0.17, None),
        (108.152, 1.81, 1.92286),
        (-57.051, d15, None),  # 15
        (0.0, d16, None),
        (16.081, 4.41, 1.58313),
        (-89.455, 3.06, None),
        (90.014, 0.63, 1.834),
        (17.078, 1.2, None),  # 20
        (34.311, 2.64, 1.437),
        (-48.019, 0.5, None),
        (20.461, 0.68, 1.95375),
        (13.96, 4.01, 1.53775),
        (-72.479, d25, None),  # 25
        (-56.965, 1.22, 2.00069),
        (-22.518, 0.83, 1.6968),
        (20.737, d28, None),
        (215.424, 4.31, 1.497),
        (-17.616, 0.75, 2.00069),  # 30
        (-33.477, 0.17, None),
        (28.721, 4.39, 1.53775),
        (-48.02, 5.31, None),
        (0.0, 2.0, 1.51633),
        (0.0, 7.16, None),  # 35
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
print(json.dumps(out))
