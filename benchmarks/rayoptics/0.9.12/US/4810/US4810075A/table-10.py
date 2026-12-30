"""Wide projection television lens with a cooled tube, F/0.91, table 10. RayOptics 0.9.12.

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
    1: (-1.701, -1.481e-06, -3.326e-10, -7.6072e-13, 2.4036e-16),
    2: (-100.0, -1.484e-06, -6.013e-10, -7.1801e-14, 8.011e-17),
    5: (-39.1825, 1.4414e-06, 1.9887e-10, -1.7072e-13, 2.7198e-16),
    6: (-5.7556, -1.4915e-07, 5.4784e-10, -2.882e-13, 2.0724e-16),
    7: (-0.2047, -5.8814e-06, -8.5215e-10, -7.0166e-13, -3.1001e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (75.303, 15.443, 1.4936),  # 1
    (649.802, 19.9291, None),
    (87.166, 9.0, 1.51827),
    (286.017, 2.5, None),
    (133.85, 14.5, 1.4936),  # 5
    (-109.235, 31.61, None),
    (-57.512, 1.97, 1.4936),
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
