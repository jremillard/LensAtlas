"""Camera lens, 5 elements, 7 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0011857, 2.7076e-05, 1.0215e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.0174, 1.0, 1.51633),  # 1
    (2.6323, 1.2006, None),
    (0.0, 6.7, 1.8061),
    (0.0, 0.55, None),
    (-28.1871, 4.3298, 1.51633),  # 5
    (-6.0338, 2.7713, None),
    (30.2102, 3.0, 1.51633),
    (-12.7211, 0.2, None),
    (26.8942, 4.0, 1.51633),
    (-6.6346, 1.5, 1.80518),  # 10
    (-28.4755, 2.217, None),
    (0.0, 1.6, 1.51633),
    (0.0, 4.4, 1.54771),
    (0.0, 0.6, None),
    (0.0, 1.31, 1.48749),  # 15
    (0.0, 0.999673, None),  # 16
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
