"""Optical disc lens or collimator, 2 elements, 11.429 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1  # not given in the patent
EPD = 0.57  # no value depends on it
DISTANCE = 12.075  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.1687, -0.0001164, 0.0, 0.0, 0.0),
    2: (-0.70223, 6.3933e-05, -8.9553e-07, -1.374e-08, 0.0),
    3: (-0.83677, 0.0050721, 0.0003249, 2.1134e-05, -3.966e-06),
    4: (-22.549, 0.012798, -0.0050484, 0.0010383, -9.0999e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.965, 2.0, 1.4981),  # 1
    (-7.055, 10.0, None),
    (2.165, 2.6, 1.4981),
    (-8.48, 1.57, None),
    (0.0, 0.6, 1.58),  # 5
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
print(json.dumps(out))
