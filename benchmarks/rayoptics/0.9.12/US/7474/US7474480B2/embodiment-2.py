"""Miniature camera lens, 4 elements, 2.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.02994, 0.006405, 0.0),
    4: (0.0, 0.056828, 0.047154, 1.08844),
    5: (0.0, -0.21431, 0.281122, -0.78924),
    8: (0.0, 0.132772, -0.11354, -0.07192),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.041, 0.1284, 1.5901),  # 1
    (0.0, 0.5, 1.474),
    (0.0, 0.13, 1.4431),
    (1.2688, 0.347, None),
    (1.9059, 0.13, 1.5148),  # 5
    (0.0, 0.5, 1.474),
    (0.0, 0.1364, 1.5901),
    (-12.3649, 0.7, None),  # 8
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
