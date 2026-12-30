"""Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 31.287, 17.249, 3.282, 4.164),
    2: (17.07, 12.755, 8.612, 10.779, 5.403),
    3: (33.35, 1.313, 3.459, 19.666, 10.892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 7.4972e-06, -3.0177e-08, 3.7983e-11, 4.3914e-15, -5.7241e-17),
    6: (0.0, -5.0236e-07, -4.4365e-08, 2.2291e-11, 5.2462e-14, -1.5899e-16),
    13: (0.0, -5.6908e-06, -8.9796e-09, 2.7547e-11, -8.3343e-15, 0.0),
    14: (0.0, 2.4077e-06, -5.0212e-09, 2.9044e-11, 0.0, 0.0),
    29: (0.0, -1.4146e-05, 3.3607e-08, -1.0652e-10, -2.4324e-14, 0.0),
    30: (0.0, -3.8458e-06, 3.848e-08, -9.6114e-11, -6.8648e-16, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (114.38, 6.5, 1.717),  # 1
        (227.77, d2, None),
        (117.378, 3.151, 1.834),
        (24.995, 9.517, None),
        (58.067, 2.626, 1.58313),  # 5
        (26.223, 11.955, None),
        (-50.973, 1.983, 1.497),
        (52.019, 6.659, 2.001),
        (1282.529, d9, None),
        (57.845, 2.232, 1.59349),  # 10
        (48.205, 3.863, 1.84666),
        (74.404, d12, None),
        (158.33, 3.643, 1.58313),
        (-160.994, 4.01, None),
        (0.0, 3.638, None),  # 15
        (-174.892, 2.101, 1.72047),
        (48.612, 11.265, 1.59282),
        (-77.512, 0.263, None),
        (107.992, 12.342, 1.497),
        (-41.323, 0.263, None),  # 20
        (59.773, 2.101, 1.8061),
        (23.768, 12.103, 1.59282),
        (800.73, d23, None),
        (204.641, 1.26, 1.762),
        (17.181, 3.866, 1.84666),  # 25
        (26.153, d26, None),
        (28.25, 10.584, 1.497),
        (-35.218, 0.688, None),
        (-103.89, 1.838, 1.8086),
        (0.0, 19.847, None),  # 30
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
