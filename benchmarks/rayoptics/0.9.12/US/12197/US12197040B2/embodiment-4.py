"""US12197040B2/embodiment-4: miniature camera lens, 8 elements, 6.51 mm, f/1.76. RayOptics 0.9.12.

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
EPD = 6.51 / 1.76
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.768, None),  # 1: stop
    (2.5978, 1.038, (1.545, 56.1)),
    (12.4057, 0.116, None),
    (9.0707, 0.32, (1.66, 20.4)),
    (5.1321, 0.587, None),  # 5
    (-42.4561, 0.398, (1.686, 18.4)),
    (14.4162, 0.071, None),
    (12.0968, 0.832, (1.566, 37.4)),
    (-13.3226, 0.586, None),
    (5.4522, 0.465, (1.66, 20.4)),  # 10
    (10.0072, 0.626, None),
    (-6.25, 0.52, (1.656, 21.3)),
    (-7.8778, -0.812, None),
    (0.0, 0.902, None),
    (5.755, 0.56, (1.587, 28.3)),  # 15
    (2.0741, 0.15, None),
    (2.5012, 0.54, (1.639, 23.5)),
    (3.0214, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.367, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.7458, 5.51463e-03, 1.09842e-03, -1.73373e-04, 2.68454e-05, 2.09442e-05, -6.60911e-06, 1.3227e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-25.5821, -4.99905e-03, 3.79294e-03, -1.49884e-03, 3.71718e-04, -7.01016e-05, 7.70899e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (19.4017, -1.25106e-02, 7.53869e-03, -3.35105e-03, 1.17331e-03, -2.79502e-04, 4.15819e-05, -1.15858e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (4.99827, -4.80836e-03, 7.55414e-04, 6.11703e-03, -8.15174e-03, 5.08626e-03, -1.59077e-03, 2.06558e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (99.0, -2.58987e-02, 1.61443e-03, -6.03632e-03, 4.87994e-03, -2.38224e-03, 6.58238e-04, -6.98573e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (49.2667, -3.67898e-02, 1.90141e-02, -2.69876e-02, 2.11083e-02, -1.04608e-02, 3.33725e-03, -5.95905e-04, 4.50262e-05, 0.0, 0.0, 0.0, 0.0),
    8: (17.457, -1.99723e-02, 1.26464e-02, -1.09135e-02, 4.3813e-03, -8.02391e-04, 6.63595e-05, -1.8747e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-20.6234, -2.01009e-02, 4.70936e-03, -1.70593e-03, 5.94924e-04, -1.79966e-04, 3.02802e-05, -1.71626e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-18.8205, 2.74402e-03, -2.06283e-03, -4.49427e-03, 2.69696e-03, -1.00601e-03, 2.53457e-04, -4.07668e-05, 3.67013e-06, -1.36403e-07, 0.0, 0.0, 0.0),
    11: (-26.9274, 5.26905e-03, 4.45048e-03, -1.03081e-02, 5.47738e-03, -1.74924e-03, 3.67488e-04, -5.03333e-05, 4.33416e-06, -2.13895e-07, 4.62171e-09, 0.0, 0.0),
    12: (-42.8768, -9.86107e-03, 1.12091e-02, -1.5899e-02, 8.77229e-03, -2.63713e-03, 4.74249e-04, -5.22609e-05, 3.46204e-06, -1.26822e-07, 1.97807e-09, 0.0, 0.0),
    13: (-98.5072, -2.22801e-02, 1.29849e-02, -1.25286e-02, 6.08771e-03, -1.60745e-03, 2.52362e-04, -2.43311e-05, 1.41738e-06, -4.58786e-08, 6.34601e-10, 0.0, 0.0),
    15: (-78.5117, -4.78526e-02, 1.6903e-02, -6.83927e-03, 1.88202e-03, -3.27105e-04, 3.78682e-05, -3.00358e-06, 1.6208e-07, -5.68941e-09, 1.16903e-10, -1.06386e-12, 0.0),
    16: (-16.3826, -4.02702e-02, 2.62749e-02, -9.65022e-03, 2.22928e-03, -3.48969e-04, 3.75268e-05, -2.74798e-06, 1.33703e-07, -4.11441e-09, 7.22003e-11, -5.48978e-13, 0.0),
    17: (-20.4159, -2.32309e-02, 3.25955e-03, 1.01533e-03, -4.95498e-04, 9.66348e-05, -1.13107e-05, 8.68105e-07, -4.46704e-08, 1.52615e-09, -3.31919e-11, 4.15689e-13, -2.28039e-15),
    18: (-0.77052, -4.47136e-02, 8.23064e-03, -1.99931e-03, 4.54383e-04, -7.10864e-05, 7.39584e-06, -5.2328e-07, 2.5458e-08, -8.40911e-10, 1.80291e-11, -2.2618e-13, 1.25875e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 15, 8: 17}  # number: front surface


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
