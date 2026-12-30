"""Endoscope objective, 5 elements, 1 to 0.977 mm, f/8.2 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d7, d10
    1: (13.262, 0.62, 0.409),
    2: (3.316, 0.401, 0.628),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.10155127, -0.037152932, 0.0026922216, 0.00088580013),
    2: (0.0, -0.17185666, 0.78355761, -0.36399038, -0.51535956),
}  # fmt: skip


def rows(d7, d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (7.142, 0.357, 1.85135),  # 1
        (0.845, 0.63, None),
        (-22.588, 2.542, 1.89286),
        (-4.064, 0.0, None),
        (0.0, 0.138, None),  # 5
        (-3.946, 0.954, 1.618),
        (-1.558, d7, None),
        (-26.081, 0.99, 1.59522),
        (-1.135, 0.408, 1.89286),
        (-1.957, d10, None),  # 10
        (0.0, 3.265, 1.5592),
        (0.0, 0.306, 1.51633),
        (0.0, 0.05, None),  # 13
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
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
