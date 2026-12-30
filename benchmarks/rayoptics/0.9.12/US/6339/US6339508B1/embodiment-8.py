"""Camera lens, 6 elements, 4.51 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.002209, -0.0001012, 1.6778e-05, -7.2348e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.224, 0.8, 1.48749),  # 1
    (5.801, 1.07, None),
    (98.436, 0.8, 1.48749),
    (6.814, 8.5, None),
    (0.0, 1.0, None),  # 5
    (-1983.367, 1.54, 1.762),
    (-9.991, 1.63, None),
    (5.507, 3.34, 1.60311),
    (-7.643, 0.8, 1.80518),
    (7.395, 3.15, None),  # 10
    (10.825, 2.05, 1.58913),
    (-9.705, 0.63, None),
    (0.0, 0.8, 1.51633),
    (0.0, 1.44, 1.54771),
    (0.0, 0.8, None),  # 15
    (0.0, 0.75, 1.51633),
    (0.0, 1.19, None),  # 17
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
