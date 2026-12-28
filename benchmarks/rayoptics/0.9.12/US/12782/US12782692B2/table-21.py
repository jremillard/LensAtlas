"""US12782692B2/table-21: wide-angle lens, 6 elements, 2.594 mm, f/2.73. RayOptics 0.9.12.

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
EPD = 2.594 / 2.73
HALF_FIELD = 67.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.259, None),  # 1: stop
    (14.185, 0.669, (1.5362, 55.62)),
    (1.78, 0.831, None),
    (14.292, 0.413, (1.6613, 20.37)),
    (9.076, 1.45, None),  # 5
    (175.132, 1.668, (1.661, 20.53)),
    (-2.883, 0.955, None),
    (6.477, 2.225, (1.5362, 55.62)),
    (-2.653, 0.005, None),
    (-2.653, 1.024, (1.6613, 20.37)),  # 10
    (10.516, 0.8, None),
    (1.949, 0.936, (1.5362, 55.62)),
    (5.14, 0.383, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.049, None),  # 15
    (0.0, 0.4, (1.5168, 64.17)),
    (0.0, 1.113, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (12.1971, 4.9787e-02, -3.1845e-02, 9.9541e-03, -1.8999e-03, 2.3537e-04, -1.9054e-05, 9.7371e-07, -2.8525e-08, 3.6471e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.378179, 8.4161e-02, -1.5454e-02, -8.6956e-02, 1.0499e-01, -7.1357e-02, 3.2277e-02, -9.1674e-03, 1.4306e-03, -9.2371e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-23.1875, 6.6425e-02, -1.0768e-02, -4.7803e-02, 8.9075e-02, -8.8325e-02, 5.8248e-02, -2.5646e-02, 7.01e-03, -1.0577e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (5.83671, 6.5441e-02, 1.1539e-02, -7.4223e-02, 1.4335e-01, -1.4901e-01, 1.0176e-01, -4.6745e-02, 1.2647e-02, -1.4621e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-29.8016, 1.4423e-02, -3.4517e-03, 1.2096e-04, 1.0317e-03, -8.4751e-04, 3.4573e-04, -7.9461e-05, 9.8233e-06, -5.1127e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.13767, -1.0094e-01, 4.8308e-02, 4.4868e-03, -2.0684e-02, 1.2146e-02, -3.5902e-03, 5.9962e-04, -5.4509e-05, 2.1323e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.13767, -1.0094e-01, 4.8308e-02, 4.4868e-03, -2.0684e-02, 1.2146e-02, -3.5902e-03, 5.9962e-04, -5.4509e-05, 2.1323e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-88.0311, -5.7789e-02, 3.4148e-02, -1.3456e-02, 3.8861e-03, -8.6115e-04, 1.4594e-04, -1.7226e-05, 1.2135e-06, -3.7658e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-8.2355, 4.9588e-02, -6.6531e-02, 4.2162e-02, -1.7554e-02, 4.7179e-03, -7.2317e-04, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    13: (-5.78626, 1.313e-03, -4.7914e-03, -4.9294e-03, 8.3461e-03, -5.6241e-03, 2.3082e-03, -6.4172e-04, 1.2579e-04, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
