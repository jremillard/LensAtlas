"""Wide-angle projection lens with room for a mirror, 88.7 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.7926, 0.043683, 0.016018, -0.0022504, -0.0021589, 5.0027e-05, 0.00020005, 5.2065e-06, -1.0894e-05, -9.8254e-07, 5.3285e-07, -1.3001e-08, -4.1201e-10, -6.2875e-10),
    2: (-0.8258, 0.037823, 0.020299, -0.0018558, -0.0017396, -0.00012068, 5.6398e-05, 7.1433e-06, 6.0355e-06, 2.0806e-06, -1.1649e-06, -3.3034e-09, -3.8326e-09, 5.5828e-09),
    10: (0.0, 0.0, 0.022242, 0.0, -0.010243, 0.0, 0.021165, 0.0, -0.023371, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.038495, 0.0, -0.001928, 0.0, 0.011803, 0.0, -0.015257, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.0927, 0.6176, 1.491),  # 1
    (-5.4464, 1.2476, None),
    (-20.9547, 0.247, 1.63854),
    (2.8056, 9.6616, None),
    (12.2003, 0.5709, 1.7552),  # 5
    (-14.8426, 2.5393, None),
    (0.0, 0.8309, None),
    (0.0, 0.281, None),
    (0.0, 0.8421, None),
    (-3.1135, 0.2583, 1.491),  # 10
    (-2.9812, 0.703, None),
    (-6.1939, 0.1123, 1.834),
    (2.1486, 0.7748, 1.48749),
    (-2.962, 0.2503, None),
    (7.1937, 1.0167, 1.48749),  # 15
    (-2.3176, 1.7348, None),
    (0.0, 2.0211, 1.80518),
    (0.0, 2.4702, 1.61272),
    (0.0, 0.0, None),  # 19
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
