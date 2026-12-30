"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, -0.012026, 0.0061795, -0.00046454, -8.0983e-05, 1.6384e-05, -7.1913e-07, -5.2512e-08, 5.9154e-09, -1.5244e-10, 2.2113e-13),
    2: (-3.7978, -0.012351, 0.0054717, -0.00039816, -5.2274e-06, -1.0954e-06, -4.9235e-07, 1.1163e-07, 3.6095e-09, -1.3941e-09, 5.7875e-11),
    21: (0.0, 0.0010284, 0.0064218, -0.00034386, 0.00022526, -6.531e-07, -4.1874e-05, -1.4716e-06, 2.2435e-06, 0.0, 0.0),
    22: (0.0, 0.0012902, 0.0063164, 0.00091654, -0.00019185, 2.0473e-06, -1.2633e-07, 2.3841e-06, -9.6755e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.9479, 1.5043, 1.491),  # 1
    (-143.5173, 0.9019, None),
    (14.8408, 0.7414, 1.81832),
    (7.1727, 1.9735, None),
    (12.8489, 0.6951, 1.72853),  # 5
    (5.3232, 3.0547, None),
    (-21.9161, 0.5792, 1.73106),
    (12.6237, 0.8274, None),
    (-223.0992, 0.4657, 1.497),
    (6.8417, 3.939, 1.72633),  # 10
    (-5.4829, 0.417, 1.835),
    (766.9188, 10.3171, None),
    (118.0204, 0.589, 1.835),
    (-47.7368, 9.3642, None),
    (0.0, 3.7462, None),  # 15
    (0.0, 4.1727, None),
    (6.2028, 1.7209, 1.62876),
    (-3.373, 0.3939, 1.83165),
    (7.4541, 2.2467, 1.497),
    (-4.1101, 0.0463, None),  # 20
    (-5.7603, 0.6896, 1.491),
    (-7.4208, 0.0463, None),
    (47.5111, 1.3731, 1.48749),
    (-4.0378, 0.2433, 1.835),
    (4.653, 1.4213, 1.497),  # 25
    (-29.0261, 0.0693, None),
    (9.9565, 1.8847, 1.497),
    (-5.0192, 1.4661, None),
    (0.0, 5.5605, 1.58913),
    (0.0, 5.1551, 1.5168),  # 30
    (0.0, 8.49292e-05, None),  # 31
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
