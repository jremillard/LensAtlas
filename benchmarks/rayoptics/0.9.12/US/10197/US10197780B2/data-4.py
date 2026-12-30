"""Zoom lens, 18 elements, 8.3 to 166 mm, f/2.7 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.41  # no value depends on it

POSITIONS = {  # d7, d13, d15, d16, d22, d25, d28
    1: (0.78, 0.92, 41.12, 20.27, 2.56, 2.3, 11.95),
    2: (28.3, 1.21, 13.31, 3.65, 4.42, 13.26, 15.76),
    3: (40.09, 1.98, 0.74, 0.85, 0.75, 14.17, 21.31),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (5390280.0, -1.82962e-05, -4.48361e-07, 2.95368e-09),
    11: (4.32864, -5.14581e-05, -4.88755e-07, 3.10878e-09),
    17: (-1.28382, 2.47991e-05, 1.6656e-08, 2.06515e-10),
    18: (-168.527, 1.03078e-05, 3.1544e-08, -6.44408e-11),
}  # fmt: skip


def rows(d7, d13, d15, d16, d22, d25, d28):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (89.736, 1.62, 1.90366),  # 1
        (53.787, 8.35, 1.43875),
        (-360.137, 0.17, None),
        (57.306, 2.47, 1.43875),
        (133.621, 0.17, None),  # 5
        (45.781, 3.44, 1.497),
        (239.7, d7, None),
        (-467.751, 0.9, 1.883),
        (13.276, 4.2, None),
        (21820.281, 1.0, 1.58313),  # 10
        (46.904, 2.98, None),
        (-17.276, 0.6, 1.43875),
        (154.536, d13, None),
        (112.378, 2.01, 1.92286),
        (-68.622, d15, None),  # 15
        (0.0, d16, None),
        (16.67, 5.14, 1.618),
        (-118.283, 4.48, None),
        (217.419, 0.63, 1.883),
        (16.052, 0.74, None),  # 20
        (20.759, 3.54, 1.43875),
        (-25.005, d22, None),
        (16.59, 0.6, 1.95375),
        (13.189, 2.35, 1.48749),
        (104.354, d25, None),  # 25
        (711.767, 1.67, 1.8081),
        (-26.063, 0.82, 1.8044),
        (17.23, d28, None),
        (73.956, 3.34, 1.48749),
        (-25.528, 0.73, 2.00069),  # 30
        (-52.147, 0.17, None),
        (32.672, 4.16, 1.48749),
        (-39.082, 4.0, None),
        (0.0, 1.8, 1.51633),
        (0.0, 8.0, None),  # 35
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
