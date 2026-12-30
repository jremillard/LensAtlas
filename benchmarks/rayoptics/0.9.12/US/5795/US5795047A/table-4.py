"""Projection lens with a very long back focus, 74.799 mm, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2904.13  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-5.46066, 3.04901e-07, -5.4046e-11, 8.92473e-15, -1.28088e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (174.721, 4.0, 1.51825),  # 1
    (75.0, 12.04, None),
    (480.0, 4.0, 1.59143),
    (115.783, 68.45, None),
    (477.613, 12.0, 1.79191),  # 5
    (-96.4, 3.5, 1.59143),
    (126.55, 157.1, None),
    (-151.669, 3.0, 1.79191),
    (1345.502, 8.5, 1.51825),
    (-140.0, 0.34, None),  # 10
    (-1345.502, 6.7, 1.51825),
    (-177.817, 0.2, None),
    (249.379, 7.4, 1.51825),
    (-294.832, 265.0, None),
    (118.58, 12.0, 1.49383),  # 15
    (0.0, 125.0, 1.4415),
    (0.0, 2.0, 1.51825),
    (0.0, 12.0, None),
    (0.0, 1.1, 1.51825),
    (0.0, 0.0, None),  # 20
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
