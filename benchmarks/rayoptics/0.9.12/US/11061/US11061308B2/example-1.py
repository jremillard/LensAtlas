"""Projection zoom lens, 12 elements, 5.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8
    1: (31.25,),
    2: (31.1,),
    3: (31.46,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.1753e-05, -3.3422e-09, 6.1662e-13, 0.0),
    2: (0.0, -6.8775e-06, 4.4761e-08, -5.9937e-11, 0.0),
    7: (0.0, -4.8632e-05, 3.2042e-07, -1.2811e-09, 0.0),
    8: (0.0, -4.5036e-05, 2.6232e-07, -1.5029e-09, 1.3924e-12),
    16: (-0.595, 4.2946e-06, 1.981e-07, -7.6998e-10, 0.0),
    17: (7.8691, 2.8853e-05, 2.0773e-07, -8.1695e-10, 0.0),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (126.022, 3.0, 1.53116),  # 1
        (27.864, 10.39, None),
        (52.663, 1.8, 1.835),
        (17.161, 9.24, None),
        (173.32, 2.0, 1.835),  # 5
        (24.92, 4.0, None),
        (70.934, 3.0, 1.53116),
        (92.441, d8, None),
        (96.864, 1.2, 1.91082),
        (19.559, 4.5, 1.71736),  # 10
        (-34.641, 1.2, 1.8515),
        (-103.445, 0.1, None),
        (50.565, 3.2, 1.53172),
        (-71.917, 2.0, None),
        (0.0, 24.0, None),  # 15
        (52.312, 3.5, 1.58913),
        (-48.814, 0.2, None),
        (339.981, 1.3, 1.84666),
        (16.274, 5.0, 1.497),
        (85.688, 0.2, None),  # 20
        (30.847, 6.2, 1.618),
        (-32.882, 3.0, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, None),  # 24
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
