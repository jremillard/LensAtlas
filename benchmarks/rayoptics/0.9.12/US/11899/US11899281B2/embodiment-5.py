"""US11899281B2/embodiment-5: wide-angle lens, 7 elements, 4.5 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.5 / 1.8
HALF_FIELD = 49.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-444.0164, 0.4176, (1.65, 23.53)),  # 1
    (-35.2605, 0.04, None),
    (2.7102, 0.5059, (1.55, 56.11)),
    (4.5138, 0.1317, None),
    (0.0, 0.2176, None),  # 5: stop
    (13.9312, 0.6026, (1.55, 56.11)),
    (-5.9351, 0.4122, None),
    (-3.2266, 0.4588, (1.68, 19.25)),
    (-8.1452, 0.3377, None),
    (-9.4265, 0.8907, (1.55, 56.11)),  # 10
    (-1.976, 0.0451, None),
    (14.6429, 0.6227, (1.67, 20.37)),
    (6.6327, 0.4186, None),
    (1.6533, 0.5247, (1.53, 55.87)),
    (1.0487, 0.8095, None),  # 15
    (0.0, 0.21, (1.52, 64.17)),
    (0.0, 0.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (15.405, 1.1267e-02, 2.6339e-03, -1.7291e-03, 5.4264e-04, -8.3368e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, 2.6779e-02, -4.2676e-04, -7.8903e-04, 7.2044e-04, -1.7429e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.5853, 2.8001e-03, -1.6317e-02, 3.7675e-02, -5.777e-02, 4.7642e-02, -2.0733e-02, 3.8239e-03, 0.0, 0.0),
    4: (-49.755, 2.327e-02, 9.095e-03, -2.5328e-01, 5.8449e-01, -6.3029e-01, 3.3213e-01, -6.8003e-02, 0.0, 0.0),
    6: (96.915, -2.5231e-02, -7.312e-03, -1.0935e-02, 2.3958e-02, -2.4242e-02, 1.2087e-02, -1.404e-03, -2.537e-04, 0.0),
    7: (11.306, -2.8187e-02, -3.3463e-03, -2.5422e-02, 5.3773e-02, -6.7521e-02, 5.0948e-02, -2.0796e-02, 3.5522e-03, 0.0),
    8: (2.8677, -8.0623e-02, 1.2022e-01, -3.7542e-01, 6.7998e-01, -7.875e-01, 5.8874e-01, -2.7203e-01, 7.0056e-02, -7.6151e-03),
    9: (7.5707, -8.9818e-02, 1.5455e-01, -2.3895e-01, 2.3345e-01, -1.4857e-01, 6.1758e-02, -1.6119e-02, 2.3793e-03, -1.4855e-04),
    10: (19.3921, -1.1079e-01, 2.236e-01, -2.2923e-01, 1.4673e-01, -6.1558e-02, 1.6867e-02, -2.8967e-03, 2.7999e-04, -1.1382e-05),
    11: (-2.1973, -2.8782e-02, 6.2264e-02, -6.0079e-02, 3.162e-02, -9.7751e-03, 1.8103e-03, -1.9306e-04, 1.0401e-05, -1.9185e-07),
    12: (-90.0189, 9.7554e-02, -6.1292e-02, 1.5311e-02, -1.2991e-03, -2.6379e-04, 7.9604e-05, -8.0323e-06, 3.4263e-07, -4.4012e-09),
    13: (0.1754, 7.7029e-02, -6.0247e-02, 2.0317e-02, -4.301e-03, 6.0148e-04, -5.5585e-05, 3.276e-06, -1.116e-07, 1.669e-09),
    14: (-7.4227, -4.1884e-02, -1.9429e-02, 1.0629e-02, -2.2023e-03, 2.5751e-04, -1.84e-05, 7.9909e-07, -1.9442e-08, 2.0385e-10),
    15: (-3.5304, -4.7823e-02, 5.6053e-03, 3.6418e-04, -1.9042e-04, 2.6321e-05, -1.9942e-06, 8.8646e-08, -2.1636e-09, 2.2362e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
