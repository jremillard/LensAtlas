"""Projection lens for a television tube, 91.7 mm, F/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1012.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.089e-07, -1.273e-10, -2.537e-14, 7.044e-18),
    10: (0.0, -2.598e-06, -8.189e-10, -1.981e-12, 1.53e-15),
    11: (0.0, -1.504e-06, -9.033e-10, -1.314e-12, 1.252e-15),
    12: (-1.0, 7.593e-07, -1.745e-09, 7.887e-13, -1.996e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (73.26, 13.57, 1.589),  # 1
    (127.47, 3.38, None),
    (101.44, 5.0, 1.49),
    (122.79, 7.65, None),
    (828.0, 5.0, 1.717),  # 5
    (135.7, 14.52, None),
    (75.4, 25.67, 1.697),
    (-92.39, 4.0, 1.717),
    (-211.69, 25.52, None),
    (-3302.63, 6.0, 1.49),  # 10
    (-228.92, 28.0, None),
    (-36.93, 4.0, 1.489),
    (-55.0, 4.7, 1.437),
    (0.0, 10.3, 1.54),
    (0.0, 0.0, None),  # 15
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
