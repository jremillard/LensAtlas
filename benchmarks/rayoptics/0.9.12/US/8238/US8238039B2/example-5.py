"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.47 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.07, 29.519, 5.843, 37.996719),
    2: (41.366, 9.146, 1.767, 64.121713),
    3: (53.61, 2.394, 1.0, 80.958748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.9888e-05, -3.904e-08, 8.4289e-11, 1.3403e-13),
    21: (5.5091, 2.3043e-05, -1.5129e-08, 5.5978e-10, -2.1966e-12),
    26: (-68.0889, 1.0757e-05, -3.209e-07, 2.3271e-09, -8.1168e-12),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (131.8145, 2.0, 1.85026),  # 1
        (66.7419, 7.5709, 1.497),
        (-1267.3183, 0.1, None),
        (60.4311, 6.4106, 1.603),
        (271.9391, d5, None),  # 5
        (280.298, 0.15, 1.55389),
        (116.0121, 1.2, 1.816),
        (14.8328, 6.7543, None),
        (-31.238, 1.0, 1.816),
        (55.8688, 0.1, None),  # 10
        (37.6211, 3.7843, 1.84666),
        (-42.5664, 1.8254, None),
        (-17.8616, 1.0, 1.788),
        (-25.2572, d14, None),
        (0.0, 0.5, None),  # 15
        (35.4547, 2.5444, 1.603),
        (-49.0607, 0.1, None),
        (27.6369, 3.0607, 1.497),
        (-35.3391, 1.0, 1.85026),
        (849.7261, 3.0, None),  # 20
        (-39.3954, 0.1, 1.55389),
        (-39.5271, 1.0, 1.5168),
        (25.0, 1.459, 1.7552),
        (40.3853, 1.5, None),
        (0.0, d25, None),  # 25
        (57.1912, 3.3608, 1.48749),
        (-26.1998, 0.5, None),
        (-31341.959, 3.499, 1.48749),
        (-19.9, 1.4, 1.744),
        (48.2777, 0.9461, None),  # 30
        (141.0745, 3.5724, 1.48749),
        (-25.6598, d32, None),  # 32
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
