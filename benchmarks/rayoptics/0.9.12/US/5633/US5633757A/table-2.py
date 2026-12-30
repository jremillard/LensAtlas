"""Projection lens for a television tube, 81.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.11598, -1.3182e-07, -4.938e-10, 4.7255e-14, 1.8457e-17),
    2: (2.87012, -2.3375e-07, -6.1698e-10, 1.8039e-13, -3.4885e-17),
    7: (0.0, 4.1461e-07, 6.9743e-10, 1.1311e-12, -6.679e-16),
    8: (10.98191, 2.1471e-06, 4.4243e-10, 1.8415e-12, -6.677e-16),
    9: (0.48931, -2.749e-06, 3.4343e-09, -2.4653e-12, 8.7469e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (76.41966, 6.335, 1.4915),  # 1
    (95.944, 18.09, None),
    (0.0, 15.0, None),
    (67.49192, 24.342, 1.6031),
    (-87.33557, 3.62, 1.7552),  # 5
    (-163.49488, 11.27, None),
    (-708.77108, 6.596, 1.4915),
    (-134.91412, 33.0, None),
    (-46.45925, 3.172, 1.5),
    (-47.1315, 9.0, 1.435),  # 10
    (0.0, 13.0, 1.563),
    (-350.0, 0.0, None),  # 12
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
