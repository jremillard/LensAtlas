"""Wide-angle projection lens with even light, 49.2 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1037.051  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.1438e-06, 6.6971e-08, 6.6016e-10, 4.6032e-12, -1.49e-14, 1.88e-17),
    2: (0.0, 2.4632e-06, 3.4507e-07, -2.4588e-09, 3.0071e-12, 8.6228e-14, -3.6929e-16),
    4: (0.0, -2.5177e-05, -1.8804e-07, 2.9206e-10, -6.4143e-13, -3.6155e-14, 1.0792e-16),
    5: (0.0, -1.1031e-05, -6.7063e-08, 5.4704e-10, 4.6228e-12, 1.6128e-14, -2.5696e-17),
    11: (0.0, -1.0937e-06, -8.8407e-10, 3.7569e-13, 2.5503e-16, -4.8636e-20, -5.8071e-24),
    12: (0.0, 1.4726e-06, -2.1298e-09, 5.1792e-13, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (28.7823, 8.0, 1.49354),  # 1
    (15.3391, 8.5, None),
    (0.0, 8.2622, None),
    (-19.2783, 8.0, 1.49354),
    (-22.0151, 0.7006, None),  # 5
    (-278.3887, 12.0, 1.79014),
    (-36.102, 5.678, None),
    (-219.4608, 3.0, 1.81264),
    (41.9952, 32.8145, 1.59142),
    (-70.2855, 37.5903, None),  # 10
    (48.8208, 16.815, 1.49354),
    (145.94, 21.3026, None),  # 12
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
