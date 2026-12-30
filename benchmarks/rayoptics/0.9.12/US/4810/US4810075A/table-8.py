"""Wide projection television lens with a cooled tube, F/0.91, table 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 819.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.701, -2.4403e-06, -6.063e-10, -7.8491e-13, 4.0809e-16),
    2: (-100.0, -2.2023e-06, -6.9173e-10, 2.8007e-14, 1.3547e-16),
    5: (-50.0, 2.0043e-06, -1.2602e-10, -4.6516e-13, 4.4626e-16),
    6: (-3.639, 1.1479e-07, 2.4464e-10, -3.6737e-13, 3.0834e-16),
    7: (-0.06641, -6.54e-06, -4.3317e-11, -1.4878e-12, -5.5273e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.996, 12.822, 1.4936),  # 1
    (625.255, 19.4141, None),
    (91.737, 9.0, 1.51827),
    (340.758, 1.5, None),
    (125.409, 14.5, 1.4936),  # 5
    (-101.808, 36.53, None),
    (-60.915, 1.97, 1.4936),
    (0.0, 3.0, 1.41),
    (0.0, 5.0, 1.5403),
    (0.0, 5.0, 1.41),  # 10
    (0.0, 12.5, 1.5403),  # 11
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
