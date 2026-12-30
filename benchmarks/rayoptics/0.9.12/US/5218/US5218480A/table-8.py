"""Wide-angle projection lens with a long back distance, 41.21 mm, F/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 820.8337  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.8361e-08, 6.287e-10, -2.7386e-13, 5.031e-17, 7.3191e-23, -9.1572e-26),
    13: (0.0, 3.1608e-06, -1.8013e-09, 7.1687e-12, -1.0824e-14, 7.7148e-18, -2.1739e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (93.1619, 7.0, 1.49354),  # 1
    (46.6574, 24.3937, None),
    (158.9949, 6.0, 1.64128),
    (53.0765, 78.0459, None),
    (-155.905, 2.2182, 1.8393),  # 5
    (22.2678, 12.0, 1.81264),
    (-219.54, 17.12, None),
    (0.0, 6.745, None),
    (-260.1993, 11.0, 1.51872),
    (-33.9132, 2.6619, 1.81264),  # 10
    (372.8117, 0.2, None),
    (110.0612, 12.0, 1.49354),
    (-89.6261, 2.8, None),
    (-80.3868, 10.0, 1.51872),
    (-52.1945, 0.0, None),  # 15
    (-257.6454, 17.0, 1.51872),
    (-50.7737, 170.0131, None),  # 17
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
