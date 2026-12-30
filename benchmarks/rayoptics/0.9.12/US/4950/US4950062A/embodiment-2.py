"""Projection lens, 6 elements, 135 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.689418, 4.69642e-08, -3.39527e-12, 4.58348e-15, 1.88991e-19),
    2: (0.0, 1.04113e-07, 8.82672e-12, 1.89312e-15, 4.80433e-19),
    7: (3.34565, 4.28321e-08, 5.99839e-11, 2.13308e-15, -4.03161e-18),
    8: (0.0, 1.50827e-07, 7.09977e-11, -9.03071e-15, -3.06209e-18),
    9: (-0.521866, -1.37984e-06, 4.65791e-10, -1.31671e-13, 4.80722e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (142.525, 13.2, 1.493834),  # 1
    (434.415, 56.25, None),
    (131.98, 26.5, 1.518253),
    (-177.338, 0.5, None),
    (-169.475, 4.8, 1.624084),  # 5
    (726.239, 16.3, None),
    (182.769, 16.3, 1.493834),
    (-215.972, 75.01, None),
    (-52.111, 5.0, 1.493834),
    (-61.111, 9.0, 1.4),  # 10
    (0.0, 10.4, 1.54),
    (0.0, -14.97736, None),  # 12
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
