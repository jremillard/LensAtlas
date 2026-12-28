"""US12099256B2/table-13: wide-angle lens, 7 elements, 3.835 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 594.0
STOP = 1
EPD = 3.835 / 1.75
HALF_FIELD = 46.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (2.453, 0.531, (1.544, 56.114)),
    (12.688, 0.333, None),
    (-13.198, 0.396, (1.538, 53.2)),
    (-3.459, 0.086, None),  # 5
    (-3.622, 0.22, (1.658, 21.31)),
    (-10.514, 0.184, None),
    (-23.93, 0.287, (1.671, 20.39)),
    (-136.004, 0.219, None),
    (-5.341, 0.891, (1.536, 54.61)),  # 10
    (-1.561, 0.081, None),
    (-5.194, 0.375, (1.545, 48.35)),
    (7.934, 0.217, None),
    (1.098, 0.587, (1.534, 55.77)),
    (0.911, 0.778, None),  # 15
    (0.0, 0.312, (1.517, 64.167)),
    (0.0, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1586, 2.9552e-03, -2.6786e-02, 1.4371e-01, -5.1655e-01, 1.0084e+00, -1.1642e+00, 7.81e-01, -2.8099e-01, 4.1594e-02),
    3: (-98.195, -1.5657e-02, 1.5487e-02, -2.298e-01, 8.2127e-01, -1.6668e+00, 1.9729e+00, -1.3573e+00, 5.0338e-01, -7.7973e-02),
    4: (98.946, -1.2122e-02, -6.4701e-02, 6.76e-02, 2.2143e-01, -1.0056e+00, 1.781e+00, -1.678e+00, 8.2955e-01, -1.7005e-01),
    5: (3.3599, -6.3762e-03, -1.1233e-01, 4.6501e-01, -1.3094e+00, 2.4295e+00, -2.8485e+00, 2.0226e+00, -7.9294e-01, 1.3123e-01),
    8: (99.0, -6.9728e-02, 1.3441e-01, -6.7174e-01, 1.4574e+00, -1.9039e+00, 1.5942e+00, -8.35e-01, 2.4806e-01, -3.1852e-02),
    9: (99.0, -3.1159e-02, 7.2667e-02, -2.758e-01, 4.2098e-01, -3.7679e-01, 2.1643e-01, -7.8231e-02, 1.6019e-02, -1.3979e-03),
    10: (8.5899, -5.027e-02, 5.1594e-02, 2.882e-02, -1.1734e-01, 1.2428e-01, -7.0327e-02, 2.3478e-02, -4.4749e-03, 3.8444e-04),
    11: (-2.3774, -8.1489e-02, 1.4067e-01, -1.8514e-01, 1.6386e-01, -9.9935e-02, 4.0715e-02, -1.0515e-02, 1.5605e-03, -1.0122e-04),
    12: (-99.0, 1.3055e-01, -4.3666e-02, -6.0973e-03, 1.0141e-02, -4.4828e-03, 1.1222e-03, -1.6544e-04, 1.3261e-05, -4.4399e-07),
    13: (-7.6169, 8.1602e-02, -2.4537e-02, -1.0661e-03, 2.0373e-03, -5.4099e-04, 7.4541e-05, -5.9209e-06, 2.6017e-07, -4.9791e-09),
    14: (-4.5344, -1.104e-03, -3.9172e-02, 2.0503e-02, -5.4806e-03, 8.6542e-04, -8.2231e-05, 4.5531e-06, -1.3201e-07, 1.4635e-09),
    15: (-2.9698, -1.8515e-02, -1.5203e-02, 1.0317e-02, -3.1713e-03, 5.5602e-04, -5.8187e-05, 3.5933e-06, -1.2079e-07, 1.7027e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
