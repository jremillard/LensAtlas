"""Camera lens, 5 elements, 6.19 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0008638107, -1.227603e-05, 1.150956e-07, 3.479994e-10),
    2: (0.0, 0.001276096, 6.582005e-06, -1.39486e-09, -5.924202e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.3581, 2.21428, 1.713),  # 1
    (4.4127, 3.5, None),
    (8.535, 2.2869, 1.84666),
    (21.4017, 5.34537, None),
    (-24.749, 1.32603, 1.84666),  # 5
    (6.9491, 2.74343, 1.6968),
    (-8.4993, 0.20001, None),
    (11.7674, 2.07174, 1.835),
    (-85.006, 3.0, None),
    (0.0, 4.328, 1.51633),  # 10
    (0.0, 3.528521, None),  # 11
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
