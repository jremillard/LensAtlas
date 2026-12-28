"""US11733492B2/embodiment-4: wide-angle lens, 7 elements, 4.383 mm, f/1.82. RayOptics 0.9.12.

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
EPD = 4.383 / 1.82
HALF_FIELD = 50.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.084, None),  # 1: stop
    (-5.046, 0.357, (1.5444, 55.82)),
    (-4.092, 0.03, None),
    (2.381, 0.553, (1.5444, 55.82)),
    (3.551, 0.436, None),  # 5
    (24.488, 0.699, (1.5444, 55.82)),
    (-4.358, 0.306, None),
    (-3.571, 0.436, (1.67, 19.39)),
    (-8.562, 0.314, None),
    (-3.337, 0.61, (1.5661, 37.71)),  # 10
    (-13.564, 0.034, None),
    (2.115, 0.733, (1.5346, 55.69)),
    (-5.409, 0.446, None),
    (3.447, 0.554, (1.5346, 55.69)),
    (1.207, 0.6, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.473, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.67954, 3.6307e-02, -1.1462e-02, 9.5262e-03, -6.256e-03, 2.9411e-03, -9.0514e-04, 1.7274e-04, -1.8593e-05, 8.6096e-07),
    3: (0.549, 8.0385e-02, -8.0271e-02, 1.0738e-01, -9.869e-02, 6.1158e-02, -2.488e-02, 6.3932e-03, -9.4187e-04, 6.0633e-05),
    4: (0.49046, 3.0803e-02, -1.3338e-01, 2.5838e-01, -2.9558e-01, 1.9219e-01, -5.9207e-02, -4.4725e-04, 4.9265e-03, -8.6759e-04),
    5: (0.49228, -6.4005e-02, 1.2141e-01, -3.6511e-01, 7.6927e-01, -1.0771e+00, 9.8338e-01, -5.6247e-01, 1.8278e-01, -2.5683e-02),
    6: (-110.12, -1.5042e-02, -1.2487e-01, 5.7044e-01, -1.6544e+00, 2.9178e+00, -3.1947e+00, 2.1143e+00, -7.7552e-01, 1.2102e-01),
    7: (0.8092, -4.4279e-02, -1.2031e-01, 4.0385e-01, -8.6272e-01, 1.1593e+00, -9.742e-01, 4.942e-01, -1.3852e-01, 1.6478e-02),
    8: (1.2534, -1.2552e-01, 1.3645e-01, -4.7399e-01, 9.1129e-01, -1.0154e+00, 7.1364e-01, -3.1847e-01, 8.3118e-02, -9.6247e-03),
    9: (-1.6017, -2.8453e-02, 2.2964e-02, -8.1178e-02, 1.0232e-01, -6.6398e-02, 2.5136e-02, -5.806e-03, 8.0732e-04, -5.3965e-05),
    10: (-0.30176, 6.22e-02, 3.3285e-02, -8.4552e-02, 6.0488e-02, -2.1838e-02, 3.8771e-03, -1.7252e-04, -3.8753e-05, 4.0886e-06),
    11: (24.102, -1.8506e-01, 1.6184e-01, -9.7912e-02, 3.929e-02, -1.0165e-02, 1.7323e-03, -1.9288e-04, 1.2846e-05, -3.8651e-07),
    12: (-12.962, 4.2045e-02, -1.5935e-02, -5.6736e-03, 4.3465e-03, -1.2448e-03, 1.9935e-04, -1.8334e-05, 9.0046e-07, -1.83e-08),
    13: (0.34829, 2.1564e-01, -1.2395e-01, 4.0492e-02, -8.9274e-03, 1.3275e-03, -1.2821e-04, 7.6102e-06, -2.504e-07, 3.4779e-09),
    14: (-2.1695, -1.0271e-01, 2.2147e-02, -3.5976e-03, 6.0203e-04, -7.9771e-05, 6.782e-06, -3.4283e-07, 9.4254e-09, -1.0893e-10),
    15: (-3.8165, -6.3857e-02, 2.094e-02, -5.3703e-03, 9.6887e-04, -1.1409e-04, 8.4728e-06, -3.8168e-07, 9.5201e-09, -1.0085e-10),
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
