"""Projection television lens, 8 lenses, F/1.17, f = 154.085 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3251.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.102844, 5.95756e-08, 2.30942e-11, 4.93011e-15, -1.27769e-18),
    4: (1.558791, 1.74913e-07, 4.03681e-11, 5.84889e-15, -1.37594e-18),
    12: (-49.96591, -9.83916e-07, -1.66624e-10, -2.74082e-14, -9.62109e-18),
    13: (-41.281257, -9.45896e-07, -2.33153e-10, 1.25368e-14, -9.48563e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.916, 20.0, 1.59162),  # 1
    (1044.694, 1.383, None),
    (169.709, 8.084, 1.49425),
    (195.844, 27.875, None),
    (4162.71, 4.619, 1.62442),  # 5
    (160.444, 37.437, None),
    (111.953, 30.0, 1.59162),
    (-108.288, 4.619, 1.62443),
    (-2172.475, 15.243, None),
    (224.015, 18.384, 1.59162),  # 10
    (-545.033, 40.75, None),
    (15810.384, 8.263, 1.49425),
    (-334.607, 11.0, None),
    (-75.0, 3.8, 1.62443),
    (0.0, 14.1, 1.40196),  # 15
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
