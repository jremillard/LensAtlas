"""Miniature camera lens, 5 elements, 5.04 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1992, 0.0043347, 0.0010409, 0.0090835, -0.034351, 0.064565, -0.068834, 0.041847, -0.013504, 0.0017706),
    2: (17.3022, -0.029093, 0.02332, -0.041072, 0.11577, -0.2343, 0.29251, -0.21864, 0.089755, -0.015587),
    3: (83.5117, -0.052178, 0.054735, -0.012462, -0.020855, 0.021196, 0.0023345, -0.017158, 0.012069, -0.0029433),
    4: (8.1278, -0.035729, 0.051931, -0.034797, 0.073969, -0.18357, 0.27, -0.2249, 0.10096, -0.01887),
    5: (13.4232, -0.054262, -0.0069274, 0.010003, -0.033697, 0.060402, -0.086183, 0.083171, -0.045932, 0.011079),
    6: (4.9735, -0.040435, -0.021076, 0.053382, -0.10773, 0.13499, -0.10796, 0.053296, -0.014843, 0.0017981),
    7: (-77.5556, -0.0034338, -0.013222, 0.0059929, -0.0035083, 0.0017825, -0.00065233, 0.00014734, -1.7436e-05, 8.2029e-07),
    8: (-1.0224, 0.02032, -0.018773, 0.0087918, -0.0031953, 0.00098307, -0.00021436, 2.895e-05, -2.1455e-06, 6.6591e-08),
    9: (-99.0, -0.1307, 0.035947, -0.0024484, -0.00057466, 0.00014968, -1.5705e-05, 8.9021e-07, -2.6745e-08, 3.3407e-10),
    10: (-6.565, -0.060532, 0.018811, -0.0037484, 0.00052813, -5.3803e-05, 3.8446e-06, -1.8187e-07, 5.1012e-09, -6.3914e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0348, 0.6638, 1.55),  # 1
    (9.8057, 0.1729, None),
    (13.4651, 0.2785, 1.67),
    (4.204, 0.4639, None),
    (-19.9749, 0.5957, 1.57),  # 5
    (-6.3365, 0.9818, None),
    (21.1756, 0.7337, 1.55),
    (-3.9556, 0.8252, None),
    (-77.5278, 0.4, 1.54),
    (1.9, 0.3865, None),  # 10
    (0.0, 0.2963, 1.52),
    (0.0, 0.264901, None),  # 12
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
