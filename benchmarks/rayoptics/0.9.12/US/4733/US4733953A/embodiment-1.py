"""Projection television lens, 4 lenses, F/1, f = 130.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2050.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.298371, -1.13396e-07, -5.18819e-12, -3.11515e-15, -5.31172e-19),
    2: (0.0, 7.61591e-08, -1.19864e-11, -1.70684e-15, 1.99136e-19),
    7: (-0.609498, -3.65481e-06, 1.52899e-09, -4.3474e-14, -5.57238e-17),
    8: (0.0, -2.26468e-06, 6.93637e-10, -5.96819e-14, -2.25483e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (92.508, 30.0, 1.49294),  # 1
    (-416.197, 23.39, None),
    (-773.49, 4.0, 1.81264),
    (420.502, 38.11, None),
    (146.358, 23.0, 1.68081),  # 5
    (-172.647, 42.44, None),
    (-56.576, 4.0, 1.49294),
    (332.193, 11.3, None),
    (0.0, 11.3, 1.50701),
    (-2350.0, 0.0, None),  # 10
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
