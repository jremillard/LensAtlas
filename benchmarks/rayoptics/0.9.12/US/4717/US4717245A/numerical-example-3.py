"""Camera lens, 11 elements, 100 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    5: (0.0, 0.003611, 4.878e-08, 3.087e-12, 2.204e-15),
    14: (0.0, -0.002901, 1.892e-07, 3.507e-11, -3.178e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (202.86, 12.38, 1.60311),  # 1
    (777.09, 0.19, None),
    (167.94, 12.38, 1.60311),
    (513.29, 0.19, None),
    (0.0, 5.8, 1.49831),  # 5
    (60.33, 16.83, 1.7725),
    (223.73, 1.93, None),
    (345.74, 5.61, 1.53172),
    (46.63, 26.11, None),
    (0.0, 18.96, None),  # 10
    (-44.54, 4.84, 1.84666),
    (513.02, 21.28, 1.883),
    (-59.36, 4.84, 1.68893),
    (0.0, 0.29, None),
    (-767.37, 12.57, 1.804),  # 15
    (-111.18, 0.29, None),
    (2131.69, 14.89, 1.7725),
    (-112.98, 0.97, None),
    (134.61, 8.41, 1.60311),
    (967.11, 74.67178, None),  # 20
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
                coefs=[*terms],  # starts with r^2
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
