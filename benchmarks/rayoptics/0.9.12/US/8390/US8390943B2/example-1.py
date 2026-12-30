"""Camera lens, 7 elements, 17.34 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.82  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (1e10, 1.405, 14.95),
    2: (155.25, 4.75, 11.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.012, -1.72584e-09, 1.61391e-07, -6.62397e-09),
    2: (0.002, -1.70425e-09, 1.61644e-06, -9.27089e-08),
    10: (-0.01, -3.46439e-05, 2.96282e-08, -9.18617e-14),
    11: (-0.015, 1.40993e-05, -7.71734e-08, 9.43176e-10),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (29.202, 0.95, 1.53071),  # 1
        (7.525, 1.38, None),
        (26.121, 2.34, 1.834),
        (-23.499, 0.69, 1.48749),
        (92.385, 1.82, None),  # 5
        (0.0, 4.13, None),
        (-11.943, 0.85, 1.75211),
        (67.908, 5.14, 1.741),
        (-10.224, 0.12, None),
        (29.259, 3.85, 1.53071),  # 10
        (-26.799, d11, None),
        (-87.241, 1.0, 1.74077),
        (150.774, d13, None),
        (0.0, 4.05, 1.51633),
        (0.0, 2.07, None),  # 15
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
