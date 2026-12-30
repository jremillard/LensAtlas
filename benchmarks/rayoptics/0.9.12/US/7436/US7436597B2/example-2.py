"""Projection lens, 13 elements, focal length 1, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, -0.005933, 0.01386, -0.002103, -0.0003605, 0.0001362, -8.198e-06, -1.255e-06, 1.207e-07, 1.036e-08, -1.168e-09),
    2: (-3.798, -0.006642, 0.01276, -0.002151, -4.993e-05, 1.287e-05, -1.173e-06, 1.866e-06, -9.16e-08, -5.958e-08, 5.852e-09),
    15: (0.0, 0.0, 0.01318, 0.0, -0.000641, 0.0, 3.83e-05, 0.0, 6.133e-06, 0.0, 0.0),
    16: (0.0, 0.0, 0.01337, 0.0, -0.0004689, 0.0, 1.79e-05, 0.0, 8.532e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.32, 1.105, 1.491),  # 1
    (-14.564, 0.582, None),
    (10.549, 0.407, 1.84666),
    (4.82, 3.043, None),
    (-33.272, 0.271, 1.6968),  # 5
    (3.324, 2.874, 1.62004),
    (-3.778, 0.997, 1.804),
    (11.27, 14.197, None),
    (0.0, 2.264, None),
    (4.795, 0.763, 1.84666),  # 10
    (18.079, 1.596, None),
    (-15.807, 0.206, 1.804),
    (2.958, 1.644, 1.497),
    (-5.021, 0.033, None),
    (-4.969, 0.416, 1.491),  # 15
    (-10.668, 0.033, None),
    (8.325, 1.463, 1.48749),
    (-3.06, 0.223, 1.834),
    (6.116, 1.343, 1.497),
    (-6.479, 0.05, None),  # 20
    (16.693, 1.607, 1.497),
    (-4.3, 3.912, None),
    (0.0, 6.184, 1.51633),
    (0.0, 0.0005892041, None),  # 24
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
