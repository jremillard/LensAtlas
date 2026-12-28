"""US11815662B2/embodiment-4: miniature camera lens, 9 elements, 9.05 mm, f/1.72. RayOptics 0.9.12.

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
EPD = 9.05 / 1.72
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.976, None),  # 1: stop
    (4.128, 1.146, (1.544, 55.9)),
    (19.122, 0.182, None),
    (5.477, 0.318, (1.634, 23.8)),
    (3.717, 0.724, None),  # 5
    (14.046, 0.303, (1.566, 37.4)),
    (8.675, 0.092, None),
    (8.723, 0.385, (1.566, 37.4)),
    (8.562, 0.1, None),
    (8.435, 1.172, (1.544, 55.9)),  # 10
    (51.056, 0.479, None),
    (16.929, 0.516, (1.544, 55.9)),
    (-75.372, 0.719, None),
    (-5.582, 0.46, (1.686, 18.4)),
    (-6.589, 0.062, None),  # 15
    (6.067, 0.999, (1.544, 55.9)),
    (12.154, 0.952, None),
    (11.947, 0.999, (1.566, 37.4)),
    (3.552, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.595, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.15512, 1.1191e-04, -9.3462e-05, 3.9688e-05, -7.9132e-06, 8.703e-07, -2.9541e-08, 0.0, 0.0),
    3: (-4.1984, -6.864e-03, 2.3843e-03, -4.6361e-04, 5.3067e-05, -2.9129e-06, 4.068e-08, 0.0, 0.0),
    4: (-20.539, -9.0502e-03, 2.7853e-03, -4.6999e-04, 5.2453e-05, -3.3712e-06, 6.1627e-08, 0.0, 0.0),
    5: (-10.754, 6.9859e-03, -1.3584e-03, 4.761e-04, -7.4393e-05, 6.0195e-06, -1.7109e-07, 0.0, 0.0),
    6: (-5.257, -6.2137e-04, -1.1766e-04, 1.8333e-05, -7.678e-06, 5.3672e-07, -5.6553e-09, 0.0, 0.0),
    7: (-42.972, -6.6844e-04, -7.6738e-05, -3.5716e-06, 7.2385e-07, 9.3846e-08, -8.6862e-09, 0.0, 0.0),
    8: (-57.39, -1.8495e-03, -7.0988e-05, 8.0213e-06, 4.5673e-07, 4.933e-08, 1.7982e-09, 0.0, 0.0),
    9: (-65.377, -2.2991e-03, -5.512e-05, -1.0586e-05, -6.7509e-07, 6.8261e-08, 7.9244e-09, 0.0, 0.0),
    10: (-51.219, -1.5825e-03, -1.6819e-04, 3.721e-06, 6.595e-07, 3.982e-08, -2.1873e-09, 0.0, 0.0),
    11: (-89.981, -4.7846e-03, -1.6748e-04, 2.6223e-06, -1.4175e-06, -2.6719e-08, 3.0993e-09, 0.0, 0.0),
    12: (-85.459, -2.9966e-03, -1.2145e-04, -3.7886e-05, 1.3822e-06, 5.8485e-08, -1.2756e-08, 0.0, 0.0),
    13: (-90.0, -6.3568e-03, 2.4381e-04, 6.9392e-05, -4.3311e-05, 7.7835e-06, -5.9025e-07, 1.6545e-08, 0.0),
    14: (0.79043, 8.3077e-06, 6.5165e-04, -1.3711e-04, 8.4543e-06, 1.0216e-06, -1.3041e-07, 3.3278e-09, 0.0),
    15: (-2.6534, -6.6035e-03, 1.0776e-03, -6.9209e-05, -4.1872e-06, 1.213e-06, -8.3666e-08, 1.9147e-09, 0.0),
    16: (-13.518, 3.2606e-03, -2.6419e-03, 3.8917e-04, -3.4005e-05, 1.5884e-06, -4.6524e-08, 1.2753e-09, -1.9227e-11),
    17: (-2.2906, 1.121e-02, -4.2608e-03, 6.1124e-04, -5.287e-05, 2.7302e-06, -7.9862e-08, 1.1798e-09, -6.4032e-12),
    18: (-0.22342, -1.7221e-02, 3.0288e-04, 9.6145e-05, -9.8525e-06, 4.8635e-07, -1.3694e-08, 2.0913e-10, -1.3429e-12),
    19: (-1.2525, -2.0382e-02, 1.8203e-03, -1.2179e-04, 5.6283e-06, -1.6281e-07, 2.627e-09, -1.9145e-11, 2.8911e-14),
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
