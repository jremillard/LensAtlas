"""Camera lens, 12 elements, 99.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, 8.669e-07, 9.23e-11, 2.783e-14, -9.209e-16, 1.576e-18, -8.587e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-1883.6, 4.7, 1.54075),
    (101.45, 3.14, None),
    (127.72, 15.68, 1.61803),
    (-281.84, 0.2, None),  # 5
    (66.355, 14.78, 1.43876),
    (202.42, 0.1, None),
    (113.83, 4.85, 1.80527),
    (89.125, 14.959, None),
    (52.33, 14.19, 1.75704),  # 10
    (381.29, 7.54, None),
    (-230.02127, 2.8, 1.61344),
    (29.64, 16.343, None),
    (0.0, 18.938, None),
    (-27.582, 2.97, 1.61344),  # 15
    (285.92, 12.52, 1.69104),
    (-41.867, 0.55, None),
    (188.36, 8.18, 1.69104),
    (-76.076, 0.1, None),
    (110.6, 10.69, 1.60303),  # 20
    (-46.305, 2.8, 1.65416),
    (153.99, 1.0, None),
    (73.918, 4.22, 1.49702),
    (158.49, 40.123, None),
    (0.0, -0.000867, None),  # 25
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
