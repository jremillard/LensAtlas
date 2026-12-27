"""US11953656B2/embodiment-1: miniature camera lens, 9 elements, 3.853 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.853 / 1.9
HALF_FIELD = 39.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.258, None),  # 1: stop
    (2.15, 0.225, (1.544, 55.9)),
    (4.211, 0.035, None),
    (2.978, 0.272, (1.639, 23.5)),
    (2.365, 0.232, None),  # 5
    (4.068, 0.312, (1.544, 55.9)),
    (5.779, 0.089, None),
    (8.946, 0.271, (1.544, 55.9)),
    (-12.579, 0.368, None),
    (-16.277, 0.498, (1.544, 55.9)),  # 10
    (-5.173, 0.062, None),
    (-2.31, 0.273, (1.639, 23.5)),
    (-4.625, 0.133, None),
    (2.462, 0.493, (1.544, 55.9)),
    (-30.052, 0.413, None),  # 15
    (-5.083, 0.251, (1.544, 55.9)),
    (-3.599, 0.398, None),
    (-5.24, 0.297, (1.535, 55.7)),
    (1.942, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.185, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.22322, 9.7309e-03, -9.3859e-03, -6.0773e-03, 6.8937e-03, -4.0774e-03, 5.2492e-03, 8.4387e-04, 2.8536e-04, -3.3082e-04),
    3: (-91.72, -2.4932e-02, 5.5788e-02, -7.0238e-02, 7.6447e-02, -4.4732e-02, 1.8709e-02, -2.8157e-03, -4.1928e-04, -9.5601e-04),
    4: (-28.651, -6.6155e-02, 1.2582e-01, -1.0918e-01, 8.2034e-02, -3.7724e-02, 1.0874e-02, -9.5634e-04, -8.9241e-04, -2.2603e-03),
    5: (-12.261, 4.2731e-02, -6.9511e-03, 4.232e-02, -4.5091e-02, 3.3177e-02, -5.4222e-03, -3.1444e-03, 1.294e-04, 9.6179e-05),
    6: (-42.872, -7.1156e-03, -3.8963e-02, -5.0104e-03, 6.2367e-02, -1.0058e-01, 8.4078e-02, -2.4824e-02, 4.6866e-04, 7.675e-04),
    7: (-75.548, -1.1109e-01, 1.506e-03, -4.8007e-02, 1.0098e-01, -8.0694e-02, 4.2825e-02, -9.0536e-03, -5.8665e-05, -2.4895e-04),
    8: (8.7149, -1.3734e-01, 2.9253e-02, -5.1151e-02, 1.1298e-01, -9.7046e-02, 3.9946e-02, -6.5608e-03, -3.7966e-04, 6.1573e-05),
    9: (-773.65, -9.4933e-02, 4.1916e-02, -5.3148e-02, 8.9555e-02, -1.0228e-01, 5.0989e-02, -9.6365e-03, 2.4318e-05, 5.1286e-05),
    10: (144.82, -6.7371e-02, 3.8455e-03, 4.2008e-03, -3.0673e-02, 3.8566e-02, -2.8535e-02, 8.0638e-03, -1.9575e-05, 1.5624e-05),
    11: (-12.338, -1.5251e-01, 6.032e-02, -6.4465e-02, 7.4914e-02, -7.1064e-02, 4.7475e-02, -2.2409e-02, 6.1899e-03, -6.9711e-04),
    12: (0.834, -1.233e-02, 7.9655e-02, -1.2357e-01, 1.2031e-01, -6.2035e-02, 1.635e-02, -1.8753e-03, 1.7699e-05, 1.4292e-05),
    13: (-3.2481, -4.5183e-02, 2.6241e-02, -1.2234e-02, 6.8477e-03, -2.8237e-05, -1.1521e-03, 2.5761e-04, 3.4144e-06, -1.5939e-07),
    14: (0.51296, -3.264e-02, -8.2004e-02, 8.786e-02, -6.7569e-02, 3.9475e-02, -1.6613e-02, 4.5735e-03, -7.2943e-04, 5.0565e-05),
    15: (140.4, 1.2818e-01, -1.4759e-01, 7.9251e-02, -2.476e-02, 4.4488e-03, -4.2348e-04, 1.5197e-05, -5.347e-07, -5.6086e-09),
    16: (1.5301, 1.1881e-01, -1.4867e-01, 7.9907e-02, -2.4713e-02, 4.4389e-03, -4.3037e-04, 1.4644e-05, -1.6022e-07, 1.1357e-07),
    17: (-8.8123, 1.3555e-01, -1.4888e-01, 7.9856e-02, -2.4693e-02, 4.4386e-03, -4.2364e-04, 1.6285e-05, -1.3494e-08, 9.7893e-10),
    18: (-2.4021, -1.0217e-01, 2.6995e-02, 9.7903e-04, -9.6168e-04, 9.017e-05, 1.7896e-06, -4.0857e-07, -3.3013e-09, -1.9463e-09),
    19: (-6.6267, -8.2931e-02, 3.9495e-02, -1.1823e-02, 2.2437e-03, -2.6143e-04, 1.706e-05, -4.8453e-07, 3.5189e-10, 5.1535e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
