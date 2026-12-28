"""US12782692B2/table-13: wide-angle lens, 6 elements, 2.371 mm, f/2.26. RayOptics 0.9.12.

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
EPD = 2.371 / 2.26
HALF_FIELD = 66.515

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.47, None),  # 1: stop
    (13.047, 0.766, (1.5362, 55.62)),
    (1.814, 0.893, None),
    (16.062, 0.414, (1.6613, 20.37)),
    (7.939, 1.508, None),  # 5
    (141.852, 1.692, (1.7292, 54.67)),
    (-2.856, 0.856, None),
    (6.758, 2.482, (1.5362, 55.62)),
    (-2.73, 0.005, None),
    (-2.73, 1.506, (1.6613, 20.37)),  # 10
    (5.181, 0.658, None),
    (1.596, 1.052, (1.5362, 55.62)),
    (6.905, 0.393, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.07, None),  # 15
    (0.0, 0.4, (1.5168, 64.17)),
    (0.0, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (11.6674, 4.9374e-02, -3.1856e-02, 9.9539e-03, -1.8999e-03, 2.3537e-04, -1.9054e-05, 9.7372e-07, -2.8522e-08, 3.6478e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.289216, 8.2996e-02, -1.5328e-02, -8.6779e-02, 1.0499e-01, -7.1347e-02, 3.2278e-02, -9.1672e-03, 1.4307e-03, -9.2429e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-7.6895, 6.7179e-02, -1.0586e-02, -4.7812e-02, 8.9068e-02, -8.8323e-02, 5.8248e-02, -2.5646e-02, 7.01e-03, -1.0577e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (8.34496, 6.5751e-02, 1.2034e-02, -7.3973e-02, 1.4261e-01, -1.4872e-01, 1.0181e-01, -4.6746e-02, 1.2637e-02, -1.4627e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-35.3181, 1.36e-02, -3.5085e-03, 1.1177e-04, 1.0289e-03, -8.4782e-04, 3.4571e-04, -7.9457e-05, 9.816e-06, 5.14e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.77715, -1.0458e-01, 4.8279e-02, 4.4595e-03, -2.067e-02, 1.2145e-02, -3.5901e-03, 5.9965e-04, -5.4487e-05, 2.1351e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.77715, -1.0458e-01, 4.8279e-02, 4.4595e-03, -2.067e-02, 1.2145e-02, -3.5901e-03, 5.9965e-04, -5.4487e-05, 2.1351e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-62.1346, -5.6764e-02, 3.4173e-02, -1.3462e-02, 3.8853e-03, -8.6099e-04, 1.4594e-04, -1.7226e-05, 1.2135e-06, -3.7656e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-7.03185, 4.9247e-02, -6.654e-02, 4.2161e-02, -1.7554e-02, 4.7178e-03, -7.2317e-04, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.93328e-07, 1.78768e-09, -1.22261e-09, 7.63165e-11, -1.61042e-12),
    13: (-4.32149, 1.4885e-03, -4.829e-03, -4.9338e-03, 8.3461e-03, -5.6241e-03, 2.3082e-03, -6.4172e-04, 1.2579e-04, -1.7614e-05, 1.75372e-06, -1.21345e-07, 5.54785e-09, -1.50678e-10, 1.84044e-12),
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
