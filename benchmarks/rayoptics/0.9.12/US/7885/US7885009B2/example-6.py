"""Projection lens, 4 elements, 7.8 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00025869, -3.2104e-06, 1.4273e-08, -2.7853e-08),
    8: (0.0, 0.00033175, -1.2454e-06, 2.2629e-07, -2.5652e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.477, 1.93, 1.8467),  # 1
    (-9.687, 1.43, None),
    (0.0, 2.47, None),
    (-3.001, 0.61, 1.8052),
    (26.588, 2.68, 1.804),  # 5
    (-5.179, 0.11, None),
    (103.568, 2.51, 1.6935),
    (-6.977, 3.19, None),
    (0.0, 9.0, 1.7725),
    (0.0, 2.1, 1.5163),  # 10
    (0.0, -0.01003715, None),  # 11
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
