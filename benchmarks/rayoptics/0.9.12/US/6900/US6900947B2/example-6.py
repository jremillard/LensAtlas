"""Zoom lens, 12 elements, 4.8 to 12.8 mm, f/2.58 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d18, d22
    1: (15.275, 1.17, 6.86, 1.072785),
    2: (8.982, 10.323, 4.0, 1.069799),
    3: (2.8, 18.245, 2.259, 1.074961),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.492, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0396, -0.0001595, -4.8677e-06, 1.1077e-07, -7.1574e-09, 0.0),
    9: (0.0745, -0.00021338, -2.7376e-06, -1.2249e-07, 0.0, 0.0),
    17: (-13.88, 0.00062509, -4.6408e-05, 3.9484e-06, -1.7953e-07, 0.0),
    18: (-1.99348, -1.3615e-06, -2.0891e-05, 1.5372e-06, 4.9048e-09, -5.3253e-09),
}  # fmt: skip


def rows(d7, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (22.792, 1.0, 1.80432),  # 1
        (6.229, 2.5, None),
        (0.0, 7.2, 1.84666),
        (0.0, 0.831, None),
        (-24.708, 0.5, 1.5168),  # 5
        (8.329, 2.145, 1.62004),
        (-32.788, d7, None),
        (0.0, 0.0, None),
        (6.608, 2.471, 1.68893),
        (5.889, 1.489, 1.7725),  # 10
        (-56.295, 0.5, 1.74077),
        (5.472, 0.711, None),
        (16.423, 1.138, 1.7433),
        (-28.916, d14, None),
        (-8.438, 0.8, 1.6727),  # 15
        (-27.478, 0.1, None),
        (14.047, 1.91, 1.522),
        (-8.669, d18, None),
        (0.0, 1.4, 1.64426),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.6168),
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
