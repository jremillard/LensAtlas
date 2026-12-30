"""Projection television lens, 7 lenses, F/1.2, f = 136.16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1262.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.59649e-07, -5.16003e-11, -6.27843e-15, -4.04854e-18),
    13: (-0.26266, -1.8212e-07, 3.40875e-11, 2.79964e-14, -1.46647e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (180.332, 15.0, 1.72391),  # 1
    (879.973, 0.3, None),
    (89.312, 15.28, 1.69661),
    (284.319, 7.01, None),
    (-5553.78, 4.38, 1.73429),  # 5
    (78.754, 48.87, None),
    (95.133, 27.63, 1.60548),
    (-187.531, 7.13, None),
    (-177.907, 3.5, 1.62409),
    (-369.324, 24.75, None),  # 10
    (595.202, 30.0, 1.4941),
    (-243.032, 28.48, None),
    (-70.293, 3.5, 1.58975),
    (0.0, 8.41, None),
    (0.0, 16.62, 1.54212),  # 15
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
