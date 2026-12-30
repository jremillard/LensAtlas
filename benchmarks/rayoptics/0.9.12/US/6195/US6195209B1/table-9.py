"""Projection lens with small lateral color for a small panel, 12.4 mm, F/5, table 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.62  # no value depends on it
DISTANCE = 1004.99  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.2449e-05, -4.5052e-07, 5.1305e-10, 6.8379e-12, -3.3826e-14, 4.6808e-17),
    2: (-0.1644, 6.4988e-05, 5.0156e-07, -1.2742e-08, 1.8984e-12, 1.2845e-12, -7.6365e-15),
    15: (0.0, 1.5415e-05, -2.424e-09, 1.5005e-10, -1.2277e-12, 5.0941e-15, -6.9312e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-135.7116, 4.0, 1.49174),  # 1
    (12.4471, 17.12749, None),
    (91.5459, 1.5, 1.72916),
    (14.5117, 4.0, 1.76182),
    (372.2407, 8.68741, None),  # 5
    (0.0, 11.2119, None),
    (-61.0315, 7.0, 1.43875),
    (-11.4137, 1.8, 1.7495),
    (-27.4207, 0.5, None),
    (147.8397, 5.5, 1.43875),  # 10
    (-25.0976, 0.5, None),
    (-213.9106, 5.0, 1.43875),
    (-29.2561, 0.25, None),
    (-162.7705, 4.0, 1.49174),
    (-37.7819, 1.72992, None),  # 15
    (0.0, 25.4, 1.71736),
    (0.0, 25.4, 1.5168),
    (0.0, 1.35, 1.5168),
    (0.0, -0.00262, None),  # 19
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
