"""Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 661.07  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.94727, -3.50375e-07, -1.92018e-09, 9.50511e-13, -8.42531e-17),
    4: (-1.991047, 3.2686e-07, -1.05073e-09, 5.17851e-13, 2.22091e-16),
    9: (8.294777, -5.37153e-07, 1.56844e-09, 2.74623e-12, -1.48515e-15),
    10: (-2.996045, -4.25158e-08, 1.14049e-09, 2.92992e-12, -9.31682e-16),
    11: (0.361044, -3.46948e-06, 5.96141e-09, -6.59211e-12, 3.03604e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (273.59, 5.54, 1.62443),  # 1
    (161.39, 0.18, None),
    (60.58, 6.0, 1.49425),
    (85.14, 18.55, None),
    (58.54, 11.61, 1.59161),  # 5
    (399.48, 6.77, None),
    (194.92, 8.71, 1.59161),
    (-160.79, 9.86, None),
    (-122.49, 6.0, 1.49425),
    (-67.27, 26.12, None),  # 10
    (-39.98, 3.77, 1.62443),
    (-43.82, 7.1, 1.42601),
    (0.0, 14.1, 1.5398),
    (-350.0, 0.0, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
