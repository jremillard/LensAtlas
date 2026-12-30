"""Zoom lens, 18 elements, 7.8 to 52.5 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d14, d20, d25, d32
    1: (0.46148, 10.49817, 0.04866, 9.40014, 24.94325),
    2: (19.55296, 1.18183, 21.06623, 0.80897, 33.53441),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -7.4055e-06, 3.842e-07, -4.2568e-09, 9.6137e-12),
    32: (0.0, 3.478e-05, 1.3174e-08, -9.2588e-11, 4.8068e-13),
}  # fmt: skip


def rows(d5, d14, d20, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (56.7539, 1.5, 1.860741),  # 1
        (30.5308, 12.0, 1.603001),
        (581.6635, 0.05, None),
        (27.2253, 7.0, 1.713),
        (79.3611, d5, None),  # 5
        (35.3746, 1.0, 1.86994),
        (8.1163, 4.3, None),
        (-15.9752, 1.0, 1.796681),
        (15.0026, 0.05, None),
        (12.9949, 3.7, 1.740771),  # 10
        (-14.3934, 0.5, None),
        (-12.6887, 1.0, 1.796681),
        (12.493, 2.0, 1.69895),
        (-102.5225, d14, None),
        (0.0, 0.7, None),  # 15
        (28.3613, 4.2, 1.54739),
        (-8.5437, 1.0, 1.796681),
        (-21.025, 0.05, None),
        (-42.2069, 2.5, 1.5168),
        (-15.7371, d20, None),  # 20
        (-27.0748, 0.6, 1.748099),
        (45.2285, 1.8, None),
        (23.0689, 1.0, 1.772789),
        (14.0001, 4.0, 1.595071),
        (57.4489, d25, None),  # 25
        (25.1038, 4.5, 1.49782),
        (-53.7101, 0.5, None),
        (-106.8877, 0.8, 1.740771),
        (19.8786, 5.4, 1.593189),
        (-52.9674, 0.1, None),  # 30
        (20.6453, 4.2, 1.51835),
        (-289.88, d32, None),  # 32
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5], first=1))
out["fg2"] = focal_length(build(table[5:14], first=6))
out["fg3"] = focal_length(build(table[14:20], first=15))
out["fg4"] = focal_length(build(table[20:25], first=21))
out["fg5"] = focal_length(build(table[25:32], first=26))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
