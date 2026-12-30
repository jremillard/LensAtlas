"""Telephoto lens, 3 elements, 34.21 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (95.3334, 0.0023192, 0.00051817, -0.00012642, 9.9896e-06, -3.576e-07, 1.8212e-09, 3.5403e-10, -1.3557e-11, 1.7492e-13),
    2: (65.8266, 0.0028955, 0.00055083, -0.00012274, 7.242e-06, 7.211e-08, -3.1409e-08, 1.7738e-09, -4.5708e-11, 4.7701e-13),
    6: (-1.4194, 0.0048022, 0.00032876, -0.00014949, 2.212e-05, -1.899e-06, 1.0311e-07, -3.5144e-09, 6.9404e-11, -6.1258e-13),
    7: (-7.5736, -0.0035681, 0.0011586, -0.00019655, 2.1735e-05, -1.5978e-06, 7.8847e-08, -2.5562e-09, 5.0255e-11, -4.6077e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-46.3508, 0.3214, 1.546),  # 1
    (-38.9853, 0.2639, None),
    (0.0, 0.025, None),
    (95.8168, 1.1864, 1.642),
    (-14.3185, 3.2033, None),  # 5
    (-3.7629, 1.1065, 1.666),
    (-4.8527, 7.4775, None),
    (0.0, 0.21, 1.517),
    (0.0, 22.620663, None),  # 9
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
