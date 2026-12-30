"""Projection television lens, 5 lenses, F/1.04, f = 95.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 970.49  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.46377, -2.3284e-07, 1.7816e-11, 2.8656e-14, -1.4324e-17),
    2: (47.919, 2.347e-07, 2.1182e-11, 3.3906e-14, -3.5796e-17),
    3: (41.1344, -1.4227e-06, -1.7688e-10, -1.0512e-13, 5.7144e-17),
    4: (-18.61, -3.3506e-07, -1.5983e-10, 9.2028e-14, 3.8715e-17),
    7: (129.51, -1.66725e-07, -2.6806e-10, 5.5037e-15, -1.9133e-17),
    8: (67.759, -6.9005e-08, -2.5787e-10, -4.824e-15, -9.6384e-18),
    9: (-3.5939, -5.9179e-06, 2.6059e-09, -1.0747e-12, 1.5484e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (67.65, 21.0, 1.49305),  # 1
    (453.663, 19.0, None),
    (-442.551, 4.0, 1.59061),
    (182.031, 9.0, None),
    (119.64, 27.0, 1.59162),  # 5
    (-83.74, 4.0, None),
    (-900.0, 9.0, 1.49305),
    (-500.0, 43.3, None),
    (-35.5, 4.0, 1.49305),
    (0.0, 10.0, 1.407),  # 10
    (0.0, 8.3, 1.537),
    (0.0, 0.0, None),  # 12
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
