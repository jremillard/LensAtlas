"""Zoom lens, 10 elements, 8.12 to 45.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.471, 26.364, 6.312, 4.165, 1.03135),
    2: (13.534, 12.153, 6.874, 6.75, 1.05352),
    3: (21.129, 2.0, 18.019, 5.994, 1.03952),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.4108e-05, -6.6234e-08, 1.4549e-09, 3.9325e-11),
    15: (0.0, -0.00038, -1.6e-05, -1.4136e-08, -2e-08),
    16: (0.0, 1.6e-05, -9.0547e-06, -5.6e-08, -1.4e-08),
    18: (0.0, 2.7046e-05, -1.1969e-07, -1.5428e-08, 2.5171e-10),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.761, 1.2, 1.84666),  # 1
        (18.658, 4.64, 1.67003),
        (143.007, d3, None),
        (37.646, 1.0, 1.72916),
        (8.182, 4.74, None),  # 5
        (-30.123, 0.8, 1.72916),
        (34.951, 0.2, None),
        (16.838, 1.92, 1.84666),
        (65.177, d9, None),
        (12.083, 2.56, 1.58913),  # 10
        (-83.412, 0.39, None),
        (6.976, 2.36, 1.62299),
        (-478.343, 0.62, 1.71736),
        (5.948, 1.23, None),
        (8.539, 1.0, 1.525),  # 15
        (8.92, d16, None),
        (15.527, 1.76, 1.63908),
        (65.783, d18, None),
        (0.0, 1.35, 1.5488),
        (0.0, 0.6, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, d22, None),  # 22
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
