"""Wide-angle projection lens with room for a mirror, 88.8 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-2.0328, 0.021299, 0.01951, -0.0012446, -0.002221, 6.9105e-06, 0.0001942, 5.7827e-06, -1.0408e-05, -9.0964e-07, 5.0373e-07, -1.2695e-08, -4.0152e-10, -6.1154e-10),
    2: (-12.1519, 0.013757, 0.022351, -0.00091357, -0.0016875, -0.00013116, 5.0747e-05, 5.7035e-06, 5.5741e-06, 2.0172e-06, -1.1054e-06, -3.2257e-09, -3.735e-09, 5.43e-09),
    10: (0.0, 0.0, 0.021451, 0.0, 0.0085464, 0.0, -0.01914, 0.0, 0.010442, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.026923, 0.0, 0.014408, 0.0, -0.020823, 0.0, 0.0077238, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.167, 0.6188, 1.491),  # 1
    (-12.0767, 1.8009, None),
    (-20.4515, 0.2588, 1.7859),
    (2.7509, 7.2527, None),
    (14.5745, 0.2914, 1.84666),  # 5
    (-14.6256, 2.9205, None),
    (0.0, 0.9788, None),
    (0.0, 0.3049, None),
    (0.0, 1.1251, None),
    (-3.7539, 0.2588, 1.51007),  # 10
    (-3.3613, 0.1398, None),
    (-26.8625, 0.5693, 1.51823),
    (-1.7308, 0.1125, 1.79952),
    (2.3438, 0.9314, 1.48749),
    (-3.0025, 0.0225, None),  # 15
    (6.4627, 1.0341, 1.48749),
    (-2.4819, 1.1172, None),
    (0.0, 2.7001, 1.80518),
    (0.0, 4.0007, 1.61272),
    (0.0, 0.0, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
