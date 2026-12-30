"""Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 660.99  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.432574, 5.88338e-08, -1.78293e-09, 8.86998e-13, -1.26176e-16),
    4: (0.682005, 8.3251e-07, -1.18e-09, 6.65665e-13, 1.15802e-16),
    9: (7.411288, -8.83314e-07, 1.4532e-09, 1.98898e-12, -5.86198e-16),
    10: (-3.168218, -3.4874e-07, 4.93225e-10, 2.7252e-12, -1.84828e-16),
    11: (0.286976, -3.44447e-06, 5.21871e-09, 5.79806e-12, 2.80143e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (370.46, 5.54, 1.62443),  # 1
    (153.91, 0.18, None),
    (58.75, 6.0, 1.49425),
    (111.72, 18.11, None),
    (58.41, 11.61, 1.59161),  # 5
    (308.14, 5.63, None),
    (259.51, 8.3, 1.59161),
    (-139.1, 10.2, None),
    (-117.71, 6.0, 1.49425),
    (-67.0, 25.54, None),  # 10
    (-38.61, 3.77, 1.62443),
    (-38.76, 7.1, 1.42601),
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
