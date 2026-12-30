"""Zoom lens, 6 elements, 3.333 to 7.0274 mm, f/2.7973 to 3.7767. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d12, d16
    1: (0.85, 5.8291, 4.63987, 0.5),
    2: (1.95549, 2.49387, 6.8696, 0.5),
    3: (0.90306, 0.85, 9.5659, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00032903, -9.6581e-07, 3.0034e-08, 2.9458e-09),
    4: (0.0, 0.00031382, 5.7936e-05, -7.3133e-06, 0.0),
    6: (0.0, 0.00051928, 4.521e-05, -4.8022e-06, 0.0),
    8: (0.0, -0.00045913, -8.3395e-06, 1.4671e-06, 0.0),
    10: (0.0, 0.0007391, 1.3508e-06, 9.9062e-06, 0.0),
    12: (0.0, 0.0023409, 2.3116e-05, -2.0528e-06, 0.0),
}  # fmt: skip


def rows(d3, d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-9.98, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, d3, None),
        (-6.43, 0.91, 1.6385),
        (4.66, 1.28, 1.7552),  # 5
        (48.99, d6, None),
        (0.0, 0.0, None),
        (4.74, 4.72, 1.6204),
        (-4.88, 0.7, 1.7552),
        (41.78, 1.06, None),  # 10
        (4.94, 1.21, 1.6204),
        (30.37, d12, None),
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),  # 15
        (0.0, d16, None),  # 16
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
