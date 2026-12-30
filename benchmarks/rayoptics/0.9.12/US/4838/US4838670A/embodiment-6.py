"""Projection television lens, 5 lenses, F/1.04, f = 86.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 816.95  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.122296, -4.37242e-07, -1.46646e-10, -9.68293e-14, 0.0),
    2: (-0.0662788, -1.67184e-07, -1.72941e-10, 3.63915e-14, 0.0),
    3: (0.00490355, -4.66618e-07, 1.04631e-10, 6.16645e-14, 0.0),
    8: (-0.0185485, -2.06671e-08, 2.7247e-11, -2.93326e-14, 0.0),
    9: (-3.23647, -8.34782e-06, 4.71201e-09, -1.90141e-12, 2.49407e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (73.359, 15.32, 1.49407),  # 1
    (-562.04, 13.85, None),
    (-358.084, 3.47, 1.57096),
    (300.0, 14.84, None),
    (161.947, 20.34, 1.59143),  # 5
    (-110.907, 6.51, None),
    (408.278, 7.0, 1.49407),
    (-748.692, 42.36, None),
    (-30.86, 3.47, 1.49407),
    (-47.511, 6.02, 1.4455),  # 10
    (0.0, 10.3, 1.54212),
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
