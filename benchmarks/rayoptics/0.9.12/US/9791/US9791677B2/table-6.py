"""Camera lens, 7 elements, 30.43 to 22.49 mm, f/3.56 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d12
    1: (1e10, 1.8, 19.92),
    2: (54.799, 7.96, 13.76),
    3: (23.92, 15.56, 6.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.32176e-05, 5.4867e-07, -1.4485e-08, 1.39256e-10),
    2: (-1.967, 0.000128821, -6.24774e-08, -1.87604e-08, 2.57096e-10),
    9: (0.0, -2.85655e-05, -1.62203e-07, 3.86801e-09, -7.91556e-11),
    10: (0.0, 7.16927e-05, 1.84655e-07, -1.83473e-09, -2.03651e-11),
    11: (0.0, -9.84785e-06, 1.29117e-06, -3.74635e-08, 3.33054e-10),
    12: (0.0, -1.28247e-05, 1.02065e-06, -3.21827e-08, 2.85706e-10),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-110.619, 1.2, 1.58913),  # 1
        (9.864, 1.57, None),
        (14.784, 2.81, 1.72342),
        (-43.126, 3.61, None),
        (0.0, 7.0, None),  # 5
        (-8.479, 0.8, 1.76182),
        (-211.11, 3.32, 1.79952),
        (-12.93, 0.1, None),
        (30.372, 4.35, 1.497),
        (-13.132, d10, None),  # 10
        (-115.656, 1.0, 1.51633),
        (16.396, d12, None),
        (634.004, 3.34, 1.83481),
        (-40.668, 16.04, None),
        (0.0, 6.08, 1.51633),  # 15
        (0.0, 0.75, None),  # 16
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
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
