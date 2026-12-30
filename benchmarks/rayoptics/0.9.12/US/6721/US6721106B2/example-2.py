"""Zoom lens, 10 elements, 4.45 to 12.7 mm, f/2.67 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d15, d19, d21
    1: (3.8, 12.939, 1.439, 2.371, 1.201781),
    2: (6.823, 5.191, 7.835, 0.7, 1.20454),
    3: (4.759, 1.49, 13.1, 1.2, 1.208287),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00056623, -2.3264e-05, 3.0123e-07),
    4: (0.0, 4.3838e-05, -2.8329e-05, 3.3275e-07),
    15: (0.0, 0.0021324, 3.2366e-05, 5.3566e-06),
    16: (0.0, 0.00095453, -0.00013928, 4.3729e-06),
    17: (0.0, 0.002012, -0.00013956, 3.8295e-06),
}  # fmt: skip


def rows(d2, d6, d15, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (12.628, 1.0, 1.58913),  # 1
        (5.734, d2, None),
        (-17.691, 0.8, 1.522),
        (8.55, 1.669, None),
        (14.585, 1.5, 1.84666),  # 5
        (75.547, d6, None),
        (0.0, 0.6, None),
        (10.478, 1.73, 1.78831),
        (48.647, 0.1, None),
        (5.925, 2.491, 1.58913),  # 10
        (20.627, 0.01, 1.514),
        (20.627, 0.7, 1.84666),
        (4.609, 0.632, None),
        (4.757, 2.626, 1.522),
        (14.654, d15, None),  # 15
        (-50.0, 1.0, 1.5834),
        (70.535, 0.591, None),
        (-94.053, 1.802, 1.7859),
        (-8.643, d19, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
