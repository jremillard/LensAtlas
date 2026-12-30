"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.00775, -4.52796e-07, 1.75905e-09, -2.80057e-13, -1.0458e-13),
    3: (0.097573, 3.56217e-07, -1.84123e-09, -3.03233e-11, -2.95016e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.11, 7.246, 1.816),  # 1
    (102.481, 2.452, 1.84666),
    (35.71, 0.282, None),
    (13.941, 2.343, 1.84666),
    (10.117, 10.292, None),  # 5
    (-8.472, 1.915, 1.84666),
    (-10.766, 0.313, None),
    (-87.472, 2.123, 1.84666),
    (156.214, 5.485, 1.816),
    (-20.433, 27.252, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.030021, None),  # 12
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
