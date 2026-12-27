"""US12724243B2/embodiment-5: miniature camera lens, 7 elements, 8.41 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 8.41 / 1.65
HALF_FIELD = 42.085

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.082, None),  # 1: stop
    (3.415, 1.315, (1.4959, 81.65)),
    (10.081, 0.359, None),
    (9.746, 0.351, (1.67, 19.39)),
    (7.756, 0.603, None),  # 5
    (50.942, 0.316, (1.67, 19.39)),
    (18.728, 0.12, None),
    (18.825, 0.816, (1.5444, 55.82)),
    (-72.901, 0.941, None),
    (-8.446, 0.519, (1.5661, 37.71)),  # 10
    (27.238, 0.078, None),
    (2.372, 0.776, (1.5346, 55.69)),
    (7.143, 1.212, None),
    (5.103, 0.614, (1.5346, 55.69)),
    (2.348, 1.064, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 0.658, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.0087201, 2.9166e-03, -6.6985e-03, 7.2005e-03, -4.4397e-03, 1.6548e-03, -3.7992e-04, 5.2451e-05, -3.9931e-06, 1.2875e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.37317, -8.745e-04, -6.1455e-03, 6.3416e-03, -3.9214e-03, 1.5286e-03, -3.7465e-04, 5.5843e-05, -4.6145e-06, 1.6175e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.017582, -6.0309e-03, -4.1581e-03, 5.1998e-03, -2.9975e-03, 1.1335e-03, -2.6609e-04, 3.6358e-05, -2.5297e-06, 6.3308e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.025094, -1.4187e-03, -8.6527e-03, 1.294e-02, -1.0519e-02, 5.47e-03, -1.7914e-03, 3.5838e-04, -4.0106e-05, 1.9332e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.14319, -4.9227e-03, -1.0543e-04, -2.9563e-03, 2.244e-03, -9.6515e-04, 2.3441e-04, -2.7939e-05, 6.8793e-07, 1.0479e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.44189, -1.438e-03, 2.5023e-05, -9.2864e-03, 9.7441e-03, -5.2526e-03, 1.6656e-03, -3.1141e-04, 3.1726e-05, -1.3545e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-0.72753, 2.6125e-03, -1.1274e-02, 4.7199e-03, -6.0564e-04, -3.3892e-04, 1.9399e-04, -4.3523e-05, 4.6793e-06, -1.9728e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-224.46, -8.3062e-04, -2.9272e-03, -5.4738e-04, 8.5408e-04, -3.5474e-04, 7.8797e-05, -9.8253e-06, 6.2567e-07, -1.506e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.269, 2.6214e-02, -1.1383e-02, 6.5674e-04, 2.3319e-03, -1.5321e-03, 4.5932e-04, -5.8156e-05, -5.6955e-06, 3.6198e-06, -6.7957e-07, 7.139e-08, -4.4638e-09, 1.5564e-10, -2.3375e-12),
    11: (-8.263, -3.2953e-02, -4.9241e-04, 6.5171e-03, -3.6587e-03, 1.1243e-03, -2.2043e-04, 2.8258e-05, -2.2849e-06, 9.9742e-08, -3.2833e-10, -2.1154e-10, 1.1263e-11, -2.5144e-13, 2.103e-15),
    12: (-5.8692, 4.9506e-03, -5.3257e-03, 1.7037e-03, -5.2526e-04, 1.1499e-04, -1.638e-05, 1.4757e-06, -7.9845e-08, 2.1954e-09, -5.521e-12, -1.0885e-12, 4.7444e-15, 7.9965e-16, -1.3304e-17),
    13: (-0.91291, 3.1836e-02, -1.3715e-02, 2.8998e-03, -4.3373e-04, 4.6373e-05, -3.1841e-06, 7.1361e-08, 1.1284e-08, -1.4823e-09, 9.2105e-11, -3.4813e-12, 8.151e-14, -1.0932e-15, 6.4502e-18),
    14: (-0.91704, -5.904e-02, 1.0294e-02, -1.2381e-03, 8.8635e-05, -3.5568e-07, -6.5153e-07, 7.4722e-08, -4.67e-09, 1.8905e-10, -5.1264e-12, 9.1385e-14, -9.9959e-16, 5.6897e-18, -1.027e-20),
    15: (-0.99991, -6.9155e-02, 1.6449e-02, -3.4017e-03, 5.5547e-04, -6.9006e-05, 6.3898e-06, -4.3583e-07, 2.1748e-08, -7.8814e-10, 2.046e-11, -3.7028e-13, 4.4347e-15, -3.1589e-17, 1.0135e-19),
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
