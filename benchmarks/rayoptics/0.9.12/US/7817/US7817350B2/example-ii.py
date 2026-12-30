"""Zoom lens, 7 elements, 4.77 to 16.22 mm, f/2.93 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (14.45, 2.64, 4.75, 0.41618),
    2: (5.98, 9.26, 3.5, 0.408428),
    3: (0.96, 18.74, 1.76, 0.440507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.95446, 0.00279257, -0.000130036, 5.53364e-06, -1.39941e-07, 1.45996e-09),
    3: (-19.3004, 0.00131757, -6.73598e-05, 3.02681e-06, -7.7452e-08, 8.09353e-10),
    6: (-0.720684, 0.000230291, 0.000102773, -3.91601e-05, 8.41609e-06, -6.70427e-07),
    11: (0.0, -0.000264377, -4.45967e-05, 4.81903e-08, 9.20816e-08, 0.0),
    14: (0.0, 0.00032497, -6.33529e-05, 7.12831e-06, -3.80055e-07, 7.60719e-09),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (120.0, 1.06, 1.8047),  # 1
        (5.422, 2.158, None),
        (13.035, 1.764, 1.9972),
        (41.661, d4, None),
        (0.0, 0.67, None),  # 5
        (4.827, 1.389, 1.8047),
        (26.757, 0.305, None),
        (27.097, 0.916, 1.72916),
        (-15.495, 0.4, 1.7552),
        (4.22, 0.497, None),  # 10
        (15.897, 0.892, 1.52996),
        (-11.144, d12, None),
        (23.104, 1.52, 1.66547),
        (-30.387, d14, None),
        (0.0, 0.5, 1.5168),  # 15
        (0.0, 0.5, None),
        (0.0, 0.37, 1.5168),
        (0.0, d18, None),  # 18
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
