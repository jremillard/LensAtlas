"""Zoom lens, 14 elements, 7.49 to 21.32 mm, f/2.73 to 3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d23, d25
    1: (1.6, 11.79, 5.515, 4.835, 1.0, 3.354945),
    2: (6.94, 6.45, 3.201, 7.149, 1.0, 3.339885),
    3: (12.28, 1.11, 1.364, 8.986, 1.0, 3.316811),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.79867e-05, -8.51838e-07, 5.84308e-09, -3.28416e-11),
    13: (-5.4216, 8.87326e-05, -2.32001e-07, -9.22059e-08, 2.40577e-09),
    23: (-0.84221, 0.000313701, -1.18733e-06, -2.37535e-09, -1.19234e-10),
}  # fmt: skip


def rows(d5, d11, d12, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (64.156, 1.4, 1.84666),  # 1
        (28.132, 2.62, 1.7725),
        (128.4, 0.1, None),
        (20.955, 2.22, 1.7725),
        (50.996, d5, None),  # 5
        (1000.0, 0.03, 1.50703),
        (143.455, 0.97, 1.8061),
        (6.301, 2.7, None),
        (-16.892, 0.8, 1.60311),
        (7.803, 3.87, 1.834),  # 10
        (-28.499, d11, None),
        (0.0, d12, None),
        (14.098, 0.03, 1.50703),
        (15.088, 2.81, 1.58913),
        (-19.434, 0.1, None),  # 15
        (7.426, 2.53, 1.62299),
        (19.392, 0.8, 1.84666),
        (5.96, d18, None),
        (-17.619, 1.0, 1.84666),
        (-54.253, 0.1, None),  # 20
        (14.179, 3.4, 1.7433),
        (-28.769, 0.1, 1.50703),
        (-19.491, d23, None),
        (0.0, 3.332, 1.5168),
        (0.0, d25, None),  # 25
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
