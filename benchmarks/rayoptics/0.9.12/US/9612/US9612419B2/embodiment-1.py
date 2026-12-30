"""Camera lens, 6 elements, 14.3 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.924, 0.000362, 2.199e-06, 8.653e-08, -1.538e-09, -1.146e-11),
    7: (0.0, -2.705e-05, -5.93e-08, -1.315e-07, 4.077e-09, 0.0),
    12: (0.0, -7.183e-05, 4.125e-07, -4.786e-09, 4.825e-11, -3.611e-13),
    13: (-0.244, 7.724e-05, 1.766e-07, 4.445e-09, -2.416e-11, 3.417e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.314, 1.191, 1.55),  # 1
    (5.695, 1.401, None),
    (9.946, 1.568, 1.83),
    (15.921, 2.593, None),
    (0.0, 2.311, None),  # 5
    (-7.341, 0.99, 1.91),
    (-11.703, 0.292, None),
    (-60.048, 3.892, 1.95),
    (-11.539, 3.208, None),
    (-8.661, 0.797, 1.71),  # 10
    (-13.517, 0.299, None),
    (-186.849, 5.652, 1.55),
    (-9.395, 19.77, None),  # 13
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
