"""Projection lens, 5 elements, 5.1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, 0.0057351, 0.0074606, -0.0037709, 0.00062994, -2.7394e-06, -2.1608e-05, 5.4335e-06, 3.3048e-07, -2.0347e-07, -5.7428e-08, 1.2638e-08, 3.5689e-09, -1.039e-09, 6.9624e-11, -6.3417e-25, 6.821e-26, 6.7382e-28, 6.7382e-30),
    2: (-1.0, 0.014208, -0.0064363, 0.011221, -0.0066982, 0.0015783, -7.0219e-05, -3.6921e-05, 7.2058e-06, 7.2865e-06, -4.7841e-06, 9.5714e-07, -5.8873e-08, 7.5887e-22, -3.5236e-22, 6.7658e-24, 6.7382e-26, 6.7382e-28, 6.7382e-30),
    9: (-1.0, 0.0014934, -8.7648e-05, -0.0005075, 5.2215e-05, 3.0917e-05, -2.8042e-06, -1.3774e-06, -9.003e-08, 3.7219e-08, 1.0919e-08, 3.937e-10, -3.4796e-10, -8.9059e-11, 1.7768e-11, -4.9916e-13, 3.354e-24, 7.5361e-28, 6.5353e-30),
    10: (-1.0, 0.00036851, 0.00055457, -0.00038292, -1.3459e-05, 2.987e-05, -3.147e-06, -5.3783e-07, 2.2632e-08, 8.4887e-09, 1.5557e-09, 4.0942e-12, -6.6117e-11, -4.2202e-12, 2.1451e-12, -1.5305e-13, -1.4483e-21, -6.9814e-29, 7.4079e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-47.189, 1.02, 1.8035),  # 1
    (4.943, 4.586, None),
    (23.728, 4.711, 1.8052),
    (-10.99, 1.295, None),
    (0.0, 3.096, None),  # 5
    (174.208, 2.464, 1.8467),
    (6.163, 4.099, 1.497),
    (-9.04, 0.329, None),
    (-146.146, 4.344, 1.5687),
    (-7.37, 1.123, None),  # 10
    (0.0, 13.6, 1.5163),
    (0.0, 0.01125065, None),  # 12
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
