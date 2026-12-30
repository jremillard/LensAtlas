"""Projection television lens with liquid cooling, 110.52 mm F/1.1, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 543.0  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.4064e-06, 8.4568e-10, -4.3914e-13, 8.2383e-17),
    4: (0.0, -1.3621e-06, 1.2674e-09, -6.8305e-13, 1.4776e-16),
    11: (0.0, -1.911e-06, 7.4199e-10, -1.5371e-12, 6.342e-17),
    12: (0.0, -1.4887e-06, 8.1016e-12, -7.9555e-13, 8.8071e-18),
    13: (0.0, -6.5405e-07, -5.5931e-10, 6.9976e-13, -2.6187e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (90.775, 25.0, 1.59162),  # 1
    (-1064.7, 1.0, None),
    (123.11, 5.0, 1.49425),
    (98.091, 13.0, None),
    (-304.14, 5.0, 1.7049),  # 5
    (156.1, 18.02, None),
    (69.091, 26.0, 1.59162),
    (-108.76, 5.0, 1.62444),
    (-185.36, 1.0, None),
    (0.0, 11.036, None),  # 10
    (162.12, 8.8, 1.49425),
    (-863.74, 11.425, None),
    (-67.517, 8.0, 1.49425),
    (-54.659, 8.0, None),
    (-48.276, 5.5, 1.62444),  # 15
    (-334.62, 26.0, 1.41651),
    (0.0, 14.15, 1.5398),  # 17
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
print(json.dumps(out))
