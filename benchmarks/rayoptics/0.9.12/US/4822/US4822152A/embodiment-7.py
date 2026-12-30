"""Zoom lens, 12 elements, 39.946 to 102.429 mm, f/4.66 to 6.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d24
    1: (2.256, 11.539, 17.353, 11.61446),
    2: (6.806, 6.989, 9.944, 29.41109),
    3: (10.995, 2.8, 3.935, 55.25321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -7.5814e-07, -3.655e-08, 3.5896e-10, -1.6527e-12),
}  # fmt: skip


def rows(d6, d11, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (348.7211, 1.5, 1.84666),  # 1
        (48.5588, 0.88, None),
        (167.0763, 3.57, 1.6968),
        (-189.4483, 0.2, None),
        (29.562, 4.5, 1.53358),  # 5
        (-170.1935, d6, None),
        (-51.6606, 1.3, 1.7725),
        (18.5047, 2.85, 1.80518),
        (159.0754, 1.9, None),
        (-50.8129, 1.3, 1.72916),  # 10
        (642.0467, d11, None),
        (0.0, 1.9126, None),
        (163.0487, 2.5985, 1.6393),
        (-28.6154, 0.1624, None),
        (20.1618, 3.432, 1.56873),  # 15
        (-77.5756, 1.15, None),
        (-24.5784, 1.6178, 1.80518),
        (37.0934, 2.3623, None),
        (1004.5794, 3.2322, 1.56444),
        (-18.5727, d20, None),  # 20
        (-45.8923, 3.65, 1.7847),
        (-20.318, 2.6559, None),
        (-16.0969, 1.6014, 1.7859),
        (421.4819, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
