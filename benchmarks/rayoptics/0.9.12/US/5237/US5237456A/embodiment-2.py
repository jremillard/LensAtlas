"""Projection lens for a television tube, 133.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2816.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.2623e-08, -5.178e-12, 1.733e-15, 3.7008e-20),
    3: (0.0, -3.8011e-07, -1.2848e-11, -2.934e-14, 3.5475e-18),
    7: (0.0, 1.2836e-08, -1.9602e-11, -4.313e-15, 1.4965e-18),
    11: (0.0, 3.8203e-08, -1.2903e-11, 7.2437e-15, -1.6859e-18),
    12: (0.0, 2.0996e-08, 9.1967e-12, 1.0826e-14, 5.7428e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (115.356, 21.43, 1.49037),  # 1
    (400.932, 10.89, None),
    (93.672, 6.0, 1.49037),
    (90.576, 22.09, None),
    (-13689.826, 4.0, 1.58557),  # 5
    (78.121, 26.61, 1.49037),
    (455.269, 1.0, None),
    (117.5, 31.98, 1.58913),
    (-155.635, 28.82, None),
    (-480.479, 10.0, 1.48928),  # 10
    (-145.335, 31.5, None),
    (-57.948, 5.0, 1.48874),
    (-65.0, 15.0, 1.4366),
    (0.0, 14.1, 1.55206),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
