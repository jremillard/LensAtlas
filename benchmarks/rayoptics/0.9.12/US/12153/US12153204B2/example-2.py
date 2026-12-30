"""Endoscope objective, 6 elements, 1 to 0.967 mm, f/7.5 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.048  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (15.223, 0.689, 0.392),
    2: (2.537, 0.355, 0.726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.14745937, -0.20620125, 0.12199511, -0.022199092),
    2: (0.0, -0.19571303, 0.97477283, -3.0360557, 0.59481829),
}  # fmt: skip


def rows(d8, d11):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (2.691, 0.355, 1.88202),  # 1
        (0.673, 0.565, None),
        (-5.814, 0.532, 1.883),
        (0.962, 1.137, 1.74),
        (-2.8713, 0.146, None),  # 5
        (0.0, 0.086, None),
        (-5.299, 0.763, 1.497),
        (-1.067, d8, None),
        (-18.047, 0.924, 1.618),
        (-1.084, 0.406, 1.85896),  # 10
        (-2.0798, d11, None),
        (0.0, 3.248, 1.5592),
        (0.0, 0.304, 1.51633),
        (0.0, 0.051, None),  # 14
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
