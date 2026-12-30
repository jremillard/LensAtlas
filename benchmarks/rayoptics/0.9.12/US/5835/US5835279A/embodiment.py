"""Eyepiece for a video helmet, 23 mm, 72 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -3.9654e-05, 2.04536e-07, -7.64518e-10, 9.72685e-13),
    6: (0.0, 8.73131e-05, 2.25467e-07, -1.39884e-09, 5.92222e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.039, 13.0493, 1.493566),  # 1
    (-24.5625, 0.5, None),
    (-58.6633, 3.0, 1.594525),
    (27.6167, 1.37234, None),
    (39.7303, 9.48924, 1.493566),  # 5
    (-15.7603, 10.068, None),
    (0.0, 1.0, 1.524365),  # 7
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
out["height_1"] = None  # this program cannot calculate it
out["height_2"] = None  # this program cannot calculate it
out["height_3"] = None  # this program cannot calculate it
out["height_4"] = None  # this program cannot calculate it
print(json.dumps(out))
