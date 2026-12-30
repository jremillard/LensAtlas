"""Projection television lens, 5 lenses, F/1, f = 90 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 845.18  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.60725e-07, -6.56669e-10, 3.31164e-14, 0.0),
    2: (0.0, -5.4827e-07, -1.78502e-10, -1.40921e-14, 0.0),
    3: (0.0, -1.07686e-07, 3.94051e-10, -1.07111e-13, 0.0),
    8: (0.0, -1e-07, -1.74224e-10, 3.31455e-14, 0.0),
    9: (-4.06477, -7.81899e-06, 3.68424e-09, -1.72102e-12, 2.89531e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (100.0, 15.0, 1.49425),  # 1
    (-212.048, 16.09, None),
    (-354.442, 3.5, 1.5713),
    (88.851, 5.4, None),
    (101.213, 28.0, 1.59162),  # 5
    (-110.245, 1.0, None),
    (267.937, 13.0, 1.49425),
    (-189.914, 44.1, None),
    (-42.093, 3.5, 1.49425),
    (0.0, 13.0, 1.4119),  # 10
    (0.0, 11.5, 1.5423),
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
