"""Wide projection television lens with a cooled tube, F/0.91, table 12. RayOptics 0.9.12.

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
    1: (-1.701, -1.6765e-06, -3.8848e-10, -7.7833e-13, 2.737e-16),
    2: (-100.0, -1.534e-06, -5.8971e-10, -6.6846e-14, 7.7986e-17),
    3: (0.0, 2.3104e-07, -1.8291e-10, -1.0619e-13, -8.2655e-18),
    4: (0.0, 1.2941e-08, 1.3888e-10, 7.4729e-14, 6.2246e-17),
    5: (-43.768, 1.4358e-06, 2.4884e-10, -4.9221e-14, 3.2732e-16),
    6: (-5.78, -2.8575e-07, 2.4323e-10, -4.0107e-13, 2.953e-16),
    7: (0.3325, -6.071e-06, -1.4308e-09, 6.5297e-13, -1.418e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (80.323, 14.586, 1.4936),  # 1
    (1240.295, 21.4751, None),
    (87.305, 9.0, 1.51827),
    (296.647, 0.5, None),
    (133.784, 14.5, 1.4936),  # 5
    (-103.66, 32.784, None),
    (-54.849, 1.97, 1.4936),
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
