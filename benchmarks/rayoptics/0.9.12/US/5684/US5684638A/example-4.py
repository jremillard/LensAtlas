"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (14.507, 7.957623),
    2: (7.35, 30.360858),
    3: (2.998, 68.006739),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.6806e-05, 3.4409e-07, -1.4305e-09, -1.1082e-11),
    2: (0.0, 2.2806e-05, 7.268e-07, 9.4648e-10, -1.2305e-11),
    7: (0.0, 4.4567e-05, 1.4847e-07, 3.8848e-09, -2.364e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (200.0, 2.0, 1.72916),  # 1
        (40.585, 4.5, None),
        (32.237, 2.5, 1.834),
        (14.188, 8.8, 1.58913),
        (-15.366, 1.0, None),  # 5
        (0.0, d6, None),
        (-44.86, 3.0, 1.6727),
        (-32.728, 5.9, None),
        (-10.98, 1.8, 1.72916),
        (-39.707, d10, None),  # 10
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
