"""Camera lens, 7 elements, 14.46 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.69  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (1e10, 1.44, 12.76),
    2: (157.16, 4.83, 9.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.536, -1.09261e-05, -5.89657e-09, 1.13666e-12),
    2: (-0.166, -2.61853e-05, -2.16439e-06, -2.45117e-08),
    10: (-0.005, -2.11108e-05, 2.61003e-08, 4.76609e-10),
    11: (-0.022, 3.54665e-05, -7.17246e-08, 1.26379e-09),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (125.562, 0.95, 1.53071),  # 1
        (6.9, 1.38, None),
        (20.818, 2.17, 1.834),
        (-20.572, 0.67, 1.48749),
        (96.761, 1.82, None),  # 5
        (0.0, 5.19, None),
        (-13.489, 0.82, 1.75211),
        (36.39, 4.58, 1.741),
        (-10.497, 0.12, None),
        (25.598, 3.82, 1.53071),  # 10
        (-24.39, d11, None),
        (-110.17, 1.0, 1.74077),
        (187.683, d13, None),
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
