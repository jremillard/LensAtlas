"""Zoom lens, 15 elements, 14.726 to 78.218 mm, f/2.866 to 4.967. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.72  # no value depends on it

POSITIONS = {  # object distance, d5, d14, d19, d22, d24, d28
    1: (1e10, 1.0, 28.734, 8.228, 3.478, 5.366, 5.0),
    2: (1e10, 15.354, 8.866, 7.546, 4.159, 7.173, 15.943),
    3: (1e10, 41.184, 1.0, 10.207, 1.499, 8.883, 29.385),
    4: (230.0, 1.0, 28.734, 7.659, 4.047, 5.366, 5.0),
    5: (222.76, 15.354, 8.866, 5.589, 6.117, 7.173, 15.943),
    6: (189.65, 41.184, 1.0, 2.386, 9.319, 8.883, 29.385),
    7: (429.65, 23.059, 1.0, 10.206, 1.499, 8.883, 47.51),
    8: (89.65, 23.059, 1.0, 2.398, 9.308, 8.883, 47.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.745e-05, -3.647e-08, 5.9e-11, -5.19e-14),
    15: (0.0, -3.017e-05, -6.668e-08, 4.48e-10, -3.9e-13),
    16: (0.0, 1.724e-05, -4.398e-08, 4.88e-10, 0.0),
    23: (0.0, 4.904e-05, -1.037e-07, 3.21e-10, 2.9e-12),
    27: (0.0, -7.598e-05, 3.521e-07, -1.64e-09, 3.9e-12),
}  # fmt: skip


def rows(d5, d14, d19, d22, d24, d28):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (236.679, 1.8, 1.8467),  # 1
        (74.73, 4.8, 1.7725),
        (404.369, 0.2, None),
        (63.998, 4.387, 1.835),
        (200.0, d5, None),  # 5
        (-14234.997, 0.2, 1.5361),
        (139.743, 1.6, 1.835),
        (15.504, 8.212, None),
        (-76.456, 1.1, 1.835),
        (31.572, 0.347, None),  # 10
        (30.386, 5.02, 1.8467),
        (-59.027, 1.164, None),
        (-38.0, 1.1, 1.835),
        (-71.863, d14, None),
        (17.169, 4.053, 1.5831),  # 15
        (-39.298, 2.5, None),
        (0.0, 3.0, None),
        (32.633, 1.2, 1.9229),
        (15.818, d19, None),
        (25.189, 5.001, 1.497),  # 20
        (-15.0, 0.9, 1.834),
        (-23.528, d22, None),
        (-74.636, 2.0, 1.8061),
        (-116.955, d24, None),
        (-14.063, 1.0, 1.834),  # 25
        (-102.927, 0.2, None),
        (24.38, 3.091, 1.8467),
        (-1000.0, d28, None),
        (0.0, 1.2, 1.5168),
        (0.0, 1.62, 1.5523),  # 30
        (0.0, 1.0, None),
        (0.0, 0.5, 1.5567),
        (0.0, 1.0, None),  # 33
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
