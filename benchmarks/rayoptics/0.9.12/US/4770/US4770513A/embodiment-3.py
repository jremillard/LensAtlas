"""Projection lens for a television tube, 152.5 mm, F/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1425.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.04e-08, -7.559e-12, 1.262e-15, -9.822e-20),
    6: (0.0, 1.683e-07, 6.758e-11, -2.936e-14, 8.893e-18),
    7: (-1.0, -8.489e-07, 1.625e-10, -6.551e-15, -8.379e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (174.189, 20.0, 1.49397),  # 1
    (-52099.519, 134.0, None),
    (111.11, 33.0, 1.62041),
    (-639.783, 12.3, None),
    (102.602, 9.0, 1.49397),  # 5
    (89.16, 50.4, None),
    (-74.937, 7.4, 1.49397),
    (0.0, 0.0, None),
    (0.0, 12.0, 1.41),
    (0.0, 7.0, 1.51953),  # 10
    (0.0, 0.0, None),  # 11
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
