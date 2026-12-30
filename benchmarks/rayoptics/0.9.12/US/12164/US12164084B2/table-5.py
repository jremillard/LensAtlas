"""Wide-angle lens, 6 elements, 5.14 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.4487, 0.0015265, -2.6036e-05, 2.9821e-07, -1.705e-09, 2.4229e-11, -8.5872e-13, 8.3636e-15, 0.0, 0.0),
    2: (-0.2623, -0.0072838, 0.00079923, -6.5362e-05, 7.7219e-06, -7.226e-07, 4.1242e-08, -1.0047e-09, 0.0, 0.0),
    3: (-10.3087, 0.010879, -0.0019253, 7.8929e-05, -1.3615e-06, 4.7712e-07, -4.441e-08, 1.131e-09, 0.0, 0.0),
    4: (-0.2636, 0.018563, -0.0010655, 0.00020316, -0.00031992, 7.5041e-05, -6.8051e-06, 2.2083e-07, 0.0, 0.0),
    5: (1.4875, 0.0050857, -0.00018047, -9.7079e-05, 2.4456e-05, -4.9288e-06, 6.4205e-07, -3.4445e-08, 0.0, 0.0),
    6: (99.0, 0.014973, -0.0065888, 0.0071941, -0.0057774, 0.0026823, -0.00065027, 6.4173e-05, 0.0, 0.0),
    8: (-66.0617, 0.022233, -0.0083333, 0.0043005, -0.002129, 0.0006204, -8.768e-05, 3.6884e-06, 0.0, 0.0),
    9: (0.9821, -0.00037845, 0.0028876, -0.0038395, 0.0017333, -0.00042198, 5.4398e-05, -2.9194e-06, 0.0, 0.0),
    10: (3.1353, -0.0064112, 0.016414, -0.012159, 0.0044254, -0.00092205, 0.00010368, -4.8197e-06, 0.0, 0.0),
    11: (74.5718, -0.014058, 0.016964, -0.0098811, 0.0035682, -0.00082612, 0.00012257, -1.1242e-05, 5.7914e-07, -1.2786e-08),
    12: (-20.7038, -0.0046684, 0.00073782, -6.9424e-05, 7.3757e-06, -8.0448e-07, 5.8143e-08, -2.4148e-09, 5.294e-11, -4.7811e-13),
    13: (-93.1006, 0.0016686, -0.00064399, 8.173e-05, -6.6966e-06, 3.7277e-07, -1.2894e-08, 2.1263e-10, 3.7281e-14, -3.12e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.1715, 1.1925, 1.55),  # 1
    (4.8907, 1.3972, None),
    (4.7255, 1.008, 1.55),
    (3.5803, 1.5707, None),
    (8.2922, 3.2862, 1.83),  # 5
    (-22.3678, 0.0507, None),
    (0.0, 0.2748, None),
    (12.4672, 2.3942, 1.55),
    (-4.4168, 0.5508, None),
    (-5.7614, 0.2612, 1.68),  # 10
    (33.4262, 0.6401, None),
    (7.417, 2.4688, 1.55),
    (-49.444, 3.6789, None),
    (0.0, 0.3, 1.51),
    (0.0, 1.611729, None),  # 15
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
