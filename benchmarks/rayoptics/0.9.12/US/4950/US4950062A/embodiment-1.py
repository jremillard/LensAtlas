"""Projection lens, 6 elements, 136.9 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.09552, -2.36725e-08, -1.86977e-11, -1.76004e-15, -2.26308e-19),
    2: (219.798, -4.88877e-08, -2.1316e-11, -2.61011e-16, -2.98844e-19),
    7: (3.52227, 7.98589e-08, 1.53595e-11, -6.4676e-15, 5.80399e-18),
    8: (-329.552, 3.93128e-07, 4.20446e-11, -6.53621e-15, 7.46446e-18),
    9: (-0.129981, -9.55362e-07, 3.2646e-10, -2.31463e-14, -7.77418e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (179.293, 13.0, 1.493834),  # 1
    (1145.071, 69.12, None),
    (114.744, 27.0, 1.518253),
    (-190.183, 0.65, None),
    (-259.096, 4.8, 1.624084),  # 5
    (329.668, 20.0, None),
    (129.605, 15.0, 1.493834),
    (-1238.692, 68.62, None),
    (-54.366, 5.0, 1.493834),
    (-60.0, 8.95, 1.4),  # 10
    (0.0, 15.0, 1.54),
    (0.0, -18.67667, None),  # 12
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
