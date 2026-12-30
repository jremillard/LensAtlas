"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (36.78808, 3.465484e-05, -8.59925e-08, 1.243466e-10, -6.474087e-14, -1.184398e-17, 2.229138e-20),
    2: (-14.46703, 3.777526e-05, -1.302444e-07, 2.354844e-10, -1.60596e-13, -2.031669e-18, 3.358394e-20),
    17: (-94.0057, 1.792592e-06, -1.355208e-07, -1.394953e-10, 2.656068e-12, -1.030218e-14, 1.494789e-17),
    18: (-2.357306, 3.537117e-06, -3.292247e-08, -4.805973e-10, 3.393695e-12, -1.007321e-14, 1.18619e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-674.0964, 4.0, 1.49113),  # 1
    (402.8421, 0.25, None),
    (37.515, 2.1, 1.804),
    (21.736, 10.77, None),
    (2217.9, 3.14, 1.712995),  # 5
    (35.336, 18.25, None),
    (313.31, 17.0, 1.816),
    (1904.3, 15.56, None),
    (33.114, 3.0, 1.80518),
    (201.15, 8.02, None),  # 10
    (0.0, 15.18, None),
    (-22.032, 1.5, 1.846658),
    (22.032, 6.6, 1.804),
    (-62.301, 2.16, None),
    (41.22, 8.0, 1.8042),  # 15
    (-45.149, 0.25, None),
    (82.62639, 3.336405, 1.49113),
    (-139.4015, 5.03, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.552027, None),  # 22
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
