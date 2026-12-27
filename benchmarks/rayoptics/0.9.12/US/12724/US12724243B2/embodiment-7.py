"""US12724243B2/embodiment-7: miniature camera lens, 7 elements, 8.21 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 8.21 / 1.65
HALF_FIELD = 42.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.068, None),  # 1: stop
    (3.489, 1.465, (1.4959, 81.65)),
    (11.216, 0.329, None),
    (9.508, 0.321, (1.67, 19.39)),
    (7.515, 0.584, None),  # 5
    (43.572, 0.334, (1.67, 19.39)),
    (16.957, 0.086, None),
    (16.647, 0.766, (1.5444, 55.82)),
    (-115.067, 0.869, None),
    (-8.625, 0.59, (1.5661, 37.71)),  # 10
    (28.306, 0.049, None),
    (2.378, 0.807, (1.5346, 55.69)),
    (7.027, 1.17, None),
    (4.881, 0.642, (1.5346, 55.69)),
    (2.31, 1.022, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.011963, 2.9246e-03, -6.7658e-03, 7.1966e-03, -4.4397e-03, 1.6547e-03, -3.7993e-04, 5.2451e-05, -3.9937e-06, 1.2886e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.28701, -9.1927e-04, -6.2161e-03, 6.3331e-03, -3.9223e-03, 1.5284e-03, -3.7462e-04, 5.5845e-05, -4.6131e-06, 1.6157e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.50321, -5.252e-03, -4.1338e-03, 5.1929e-03, -2.9968e-03, 1.1335e-03, -2.6611e-04, 3.6358e-05, -2.5269e-06, 6.3452e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.61927, -1.4202e-03, -8.6442e-03, 1.2941e-02, -1.0516e-02, 5.4695e-03, -1.7916e-03, 3.5838e-04, -4.011e-05, 1.9351e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.189, -5.4402e-03, -4.2085e-05, -2.9564e-03, 2.2433e-03, -9.6369e-04, 2.3409e-04, -2.7966e-05, 6.9219e-07, 1.0527e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.035147, -1.497e-03, 6.6637e-05, -9.2926e-03, 9.7429e-03, -5.2525e-03, 1.6657e-03, -3.1141e-04, 3.1722e-05, -1.3536e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.8464, 2.5477e-03, -1.1241e-02, 4.7049e-03, -6.0675e-04, -3.3839e-04, 1.9407e-04, -4.3535e-05, 4.6729e-06, -1.9587e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-99.764, -1.4406e-03, -2.9109e-03, -5.389e-04, 8.5316e-04, -3.5467e-04, 7.8799e-05, -9.8271e-06, 6.255e-07, -1.4988e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.58338, 2.5887e-02, -1.1367e-02, 6.4915e-04, 2.3319e-03, -1.5321e-03, 4.5932e-04, -5.8155e-05, -5.6955e-06, 3.6198e-06, -6.7957e-07, 7.139e-08, -4.4638e-09, 1.5564e-10, -2.3377e-12),
    11: (-6.4647, -3.3122e-02, -4.8687e-04, 6.5174e-03, -3.6587e-03, 1.1243e-03, -2.2043e-04, 2.8258e-05, -2.2849e-06, 9.9742e-08, -3.2829e-10, -2.1154e-10, 1.1263e-11, -2.5145e-13, 2.104e-15),
    12: (-5.9567, 5.3324e-03, -5.3497e-03, 1.7037e-03, -5.252e-04, 1.15e-04, -1.638e-05, 1.4757e-06, -7.9845e-08, 2.1953e-09, -5.524e-12, -1.0887e-12, 4.7381e-15, 7.9989e-16, -1.3227e-17),
    13: (-0.89563, 3.1868e-02, -1.3716e-02, 2.8996e-03, -4.3372e-04, 4.6373e-05, -3.1841e-06, 7.1361e-08, 1.1284e-08, -1.4823e-09, 9.2105e-11, -3.4813e-12, 8.151e-14, -1.0932e-15, 6.4501e-18),
    14: (-1.0099, -5.905e-02, 1.0295e-02, -1.2381e-03, 8.8635e-05, -3.5566e-07, -6.5153e-07, 7.4722e-08, -4.67e-09, 1.8905e-10, -5.1264e-12, 9.1385e-14, -9.9959e-16, 5.6897e-18, -1.0269e-20),
    15: (-0.99818, -6.9155e-02, 1.6449e-02, -3.4017e-03, 5.5547e-04, -6.9006e-05, 6.3898e-06, -4.3583e-07, 2.1748e-08, -7.8814e-10, 2.046e-11, -3.7028e-13, 4.4347e-15, -3.1589e-17, 1.0135e-19),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
