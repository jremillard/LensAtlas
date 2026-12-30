"""Projection television lens, 8 lenses, F/1.17, f = 158.212 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3300.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.483434, 8.72496e-08, 1.78884e-11, 4.66804e-15, -1.08017e-18),
    4: (2.097083, 2.02258e-07, 2.82199e-11, 6.69694e-15, -1.36763e-18),
    12: (11.814432, -6.72432e-07, -3.15628e-10, 1.47672e-14, -8.24551e-18),
    13: (-35.619087, -7.64418e-07, -3.52568e-10, 4.08794e-14, -8.29197e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (134.434, 20.0, 1.59162),  # 1
    (646.041, 1.383, None),
    (190.461, 8.084, 1.49425),
    (227.923, 27.875, None),
    (1970.836, 4.619, 1.62442),  # 5
    (155.864, 37.904, None),
    (113.496, 30.0, 1.59162),
    (-112.11, 4.619, 1.62443),
    (-1945.072, 14.975, None),
    (214.008, 16.786, 1.59162),  # 10
    (-1098.686, 42.167, None),
    (-2011.495, 8.263, 1.49425),
    (-275.753, 11.0, None),
    (-75.0, 3.66, 1.62443),
    (0.0, 14.5, 1.40196),  # 15
    (0.0, 14.5, 1.5398),
    (-550.0, 0.0, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
