"""Projection television lens, 7 lenses, F/1.2, f = 136.06 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1255.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.79682e-07, -1.00774e-10, -2.63511e-15, -8.40265e-18),
    12: (0.0, -6.26348e-08, 1.21598e-11, -3.59835e-15, 8.93349e-18),
    13: (-0.663848, 2.91461e-07, -5.70343e-11, 6.52599e-14, -1.3889e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (188.804, 13.0, 1.72391),  # 1
    (-16170.78, 2.2, None),
    (80.81, 15.28, 1.69661),
    (180.905, 7.01, None),
    (1321.456, 4.38, 1.73429),  # 5
    (73.787, 49.91, None),
    (95.025, 27.0, 1.60548),
    (-170.859, 7.86, None),
    (-158.489, 3.5, 1.58975),
    (-519.291, 35.97, None),  # 10
    (370.742, 5.0, 1.4941),
    (-326.152, 30.46, None),
    (-60.847, 3.5, 1.58975),
    (-90.0, 15.99, 1.41),
    (0.0, 7.0, 1.54212),  # 15
    (0.0, 0.0, None),  # 16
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
