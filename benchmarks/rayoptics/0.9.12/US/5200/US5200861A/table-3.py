"""Wide-angle projection lens with even light, 48.2 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1013.898  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.1254e-05, 5.6903e-08, -6.2128e-10, 4.5344e-12, -1.4394e-14, 2.026e-17),
    2: (0.0, 2.0543e-05, 1.8301e-07, -1.1631e-09, 5.8893e-12, 3.9371e-15, 2.7849e-17),
    4: (0.0, -2.0543e-05, -1.8301e-07, 1.1631e-09, -5.8893e-12, -3.9371e-15, -2.7849e-17),
    5: (0.0, -2.1254e-05, -5.6903e-08, 6.2128e-10, -4.5344e-12, 1.4394e-14, -2.026e-17),
    13: (0.0, -2.5664e-06, 2.2422e-10, -1.2244e-13, 1.0463e-17, 1.8431e-20, -4.265e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.8015, 5.5, 1.49378),  # 1
    (18.8153, 11.98, None),
    (0.0, 11.1499, None),
    (-18.8153, 5.5, 1.49378),
    (-32.8015, 0.2, None),  # 5
    (-185.2716, 13.0, 1.51872),
    (-32.2108, 14.885, None),
    (237.7289, 27.0, 1.51872),
    (-40.1654, 3.5, 1.81264),
    (-150.1598, 0.2, None),  # 10
    (77.1191, 21.0, 1.51872),
    (0.0, 0.2, None),
    (74.9029, 12.0, 1.49378),
    (-500.0, 52.5522, None),
    (0.0, 7.5, 1.52458),  # 15
    (0.0, 0.0071, None),  # 16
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
