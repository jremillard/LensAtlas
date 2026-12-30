"""Projection television lens, 8 lenses, F/1.2, f = 136.03 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1108.2  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.3581e-07, -3.655e-11, 9.8494e-15, -1.6146e-18),
    11: (0.0, -2.3397e-07, 4.3022e-11, 5.1789e-14, -3.6507e-18),
    12: (0.40154, 2.7161e-07, -4.9434e-11, 7.7199e-14, -2.7088e-17),
    13: (1.705, -8.7902e-08, -1.3213e-11, 1.3403e-15, 8.3676e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (212.021, 14.5, 1.71641),  # 1
    (-1140.618, 1.0, None),
    (85.305, 15.0, 1.69686),
    (173.34, 10.5, None),
    (0.0, 4.0, 1.7049),  # 5
    (77.595, 56.0, None),
    (92.547, 26.0, 1.59161),
    (-121.6, 3.5, 1.62443),
    (-274.568, 35.8, None),
    (1151.15, 6.5, 1.49425),  # 10
    (-233.153, 23.73, None),
    (-95.121, 7.0, 1.49425),
    (-100.986, 6.5, None),
    (-71.996, 3.2, 1.62443),
    (0.0, 20.8, 1.41),  # 15
    (0.0, 7.0, 1.5423),
    (0.0, 0.0, None),  # 17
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
