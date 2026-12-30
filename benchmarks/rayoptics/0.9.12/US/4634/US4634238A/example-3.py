"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -6.1752e-08, -1.4254e-11, 9.1127e-16, 3.8428e-20),
    3: (-1.0, 1.2854e-07, -1.117e-11, -1.459e-15, 1.2194e-18),
    4: (-1.0, 3.5303e-07, -7.0666e-11, 1.4005e-14, -9.1001e-19),
    5: (-1.0, -2.581e-06, -1.2255e-09, 1.5124e-12, -7.2027e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (155.409816, 2.7, 1.492),  # 1
    (155.41, 139.0, None),
    (66.7334, 30.9, 1.492),
    (-137.722077, 77.2, None),
    (-61.580147, 3.0, 1.492),  # 5
    (0.0, 2.235271, None),  # 6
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
