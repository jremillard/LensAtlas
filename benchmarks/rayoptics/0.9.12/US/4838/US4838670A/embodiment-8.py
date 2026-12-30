"""Projection television lens, 4 lenses, F/1.04, f = 104.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 947.03  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1595, -1.18535e-07, -3.01683e-11, 1.98036e-14, -1.14e-17),
    2: (42.8866, 1.33678e-07, -1.06863e-11, -7.06928e-15, -6.01613e-18),
    3: (100.0, -4.62708e-07, -1.67441e-10, 1.98711e-14, 1.74346e-17),
    4: (-4.4996, -7.37928e-08, -1.39146e-10, -4.02782e-14, 2.22904e-17),
    7: (0.7944, -3.48399e-07, -8.65361e-10, 5.92509e-14, 2.45463e-18),
    8: (2.2086, 1.86078e-07, -9.81148e-10, 2.15728e-13, 2.99293e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (72.26, 19.76, 1.49425),  # 1
    (353.891, 22.85, None),
    (-5000.0, 3.5, 1.59201),
    (142.545, 10.0, None),
    (94.234, 31.0, 1.59162),  # 5
    (-112.498, 6.0, None),
    (13819.94, 6.25, 1.49425),
    (5450.921, 44.5, None),
    (-55.883, 5.5, 1.62444),
    (0.0, 15.99, 1.41),  # 10
    (0.0, 7.0, 1.5423),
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
