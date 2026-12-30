"""Telephoto lens, 4 elements, 11.78 mm, f/3.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.808, 0.00018012, -0.00010489, 0.00017842, -0.00011071, 4.7293e-06, 0.0, 0.0),
    2: (0.0, -0.01637, 0.010449, -0.0034833, 0.00033847, 8.9485e-06, 0.0, 0.0),
    4: (20.916, -0.010719, 0.0098472, -0.00345, 0.00046384, 0.0, 0.0, 0.0),
    5: (-0.33453, 0.013007, 0.014907, -0.0084736, 0.0044781, -0.00023155, 4.6495e-05, 0.0),
    6: (0.0, -0.014117, 0.020848, -0.012386, 0.0022916, 0.0011916, -4.9373e-05, -0.00010456),
    7: (41.653, -0.029668, 0.028194, -0.022775, 0.011194, -0.0039727, 0.00085661, -4.56e-05),
    8: (0.0, -0.027771, 0.011954, -0.010476, 0.005958, -0.0019972, -2.3998e-05, 0.00011881),
    9: (12.85, -0.010593, 0.0012442, -0.00018158, -0.00011865, 0.00010616, -5.3852e-05, 1.0507e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.065, 1.055, 1.54),  # 1
    (22.537, 0.08, None),
    (0.0, 0.08, None),
    (15.669, 2.641, 1.66),
    (3.468, 0.816, None),  # 5
    (-172.277, 0.633, 1.54),
    (16.494, 0.463, None),
    (-14.612, 0.902, 1.66),
    (-7.991, 0.1, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 4.2, None),  # 11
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
