"""Projection lens for a television tube, 171.5 mm, F/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3165.38  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.08e-07, 9.1364e-12, -1.271e-14, 7.9e-19),
    6: (0.0, 5.9277e-08, 1.8607e-11, -1.1206e-14, 8.99999e-19),
    10: (0.0, 5.0251e-07, 3.9743e-12, -1.2944e-14, -6.6e-19),
    11: (3.0, 7.0825e-07, 2.2425e-11, -7.9135e-15, -2.6e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (110.623, 20.0, 1.59143),  # 1
    (174.644, 11.0, None),
    (159.145, 8.0, 1.734317),
    (101.559, 11.0, None),
    (110.48, 10.0, 1.49416),  # 5
    (139.7, 66.0, None),
    (122.327, 41.0, 1.59143),
    (-103.478, 6.0, 1.734317),
    (-184.645, 25.0, None),
    (1250.0, 9.0, 1.49416),  # 10
    (1190.0, 57.9943, None),
    (-80.551, 7.0, 1.62409),
    (0.0, 21.0, 1.41528),
    (0.0, 7.0, 1.53604),
    (0.0, 0.0, None),  # 15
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
