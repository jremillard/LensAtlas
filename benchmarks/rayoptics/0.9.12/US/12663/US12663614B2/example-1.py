"""US12663614B2/example-1: wide-angle lens, 6 elements, 4.303 mm. RayOptics 0.9.12.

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
EPD = 4.303 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 50.014

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.2396, 0.3753, (1.546, 56.241)),  # 1
    (-4.4483, 0.05, None),
    (2.2768, 0.3054, (1.619, 25.9402)),
    (1.9091, 0.3104, None),
    (0.0, 0.2049, None),  # 5: stop
    (11.4563, 0.6556, (1.546, 56.241)),
    (-3.2842, 0.3742, None),
    (-2.603, 0.45, (1.6773, 19.2373)),
    (-6.8792, 0.5317, None),
    (132.9675, 0.8344, (1.546, 56.241)),  # 10
    (-2.2669, 0.7245, None),
    (2.0456, 0.64, (1.5369, 55.6518)),
    (1.0556, 0.6276, None),
    (0.0, 0.21, (1.5183, 64.1973)),
    (0.0, 0.6362, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-24.99, 9.832e-02, -6.866e-02, 4.654e-02, 5.972e-02, -3.018e-01, 5.784e-01, -6.804e-01, 5.388e-01, -2.961e-01, 1.134e-01, -2.971e-02, 5.081e-03, -5.113e-04, 2.296e-05),
    2: (-56.1, 2.811e-01, -8.944e-01, 2.631e+00, -5.986e+00, 1.029e+01, -1.325e+01, 1.275e+01, -9.116e+00, 4.801e+00, -1.83e+00, 4.894e-01, -8.692e-02, 9.188e-03, -4.366e-04),
    3: (-4.792, 2.174e-01, -1.089e+00, 4.861e+00, -1.877e+01, 5.765e+01, -1.348e+02, 2.356e+02, -3.048e+02, 2.895e+02, -1.988e+02, 9.591e+01, -3.081e+01, 5.914e+00, -5.131e-01),
    4: (-2.878, -1.456e-01, 2.031e+00, -2.563e+01, 2.147e+02, -1.22e+03, 4.854e+03, -1.384e+04, 2.858e+04, -4.278e+04, 4.593e+04, -3.445e+04, 1.712e+04, -5.068e+03, 6.756e+02),
    6: (14.98, -6.067e-02, 9.494e-01, -1.133e+01, 8.332e+01, -4.077e+02, 1.385e+03, -3.353e+03, 5.859e+03, -7.404e+03, 6.699e+03, -4.228e+03, 1.767e+03, -4.392e+02, 4.914e+01),
    7: (5.945, 4.13e-02, -1.421e+00, 1.305e+01, -7.529e+01, 2.91e+02, -7.845e+02, 1.512e+03, -2.111e+03, 2.138e+03, -1.554e+03, 7.901e+02, -2.666e+02, 5.358e+01, -4.853e+00),
    8: (0.41728, -1.2526e-01, 2.5403e-02, -3.7442e-02, 6.8485e-02, -3.9811e-02, 8.6156e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-52.17, -1.0374e-01, 3.0336e-02, -1.4304e-02, 1.1445e-02, -4.4408e-03, 6.5468e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-99.0, -3.9596e-02, 1.3069e-01, -2.7209e-01, 3.4143e-01, -2.7678e-01, 1.4654e-01, -4.8202e-02, 7.6255e-03, 7.887e-04, -7.1261e-04, 1.7242e-04, -2.219e-05, 1.5318e-06, -4.4712e-08),
    11: (-2.223, -6.295e-02, 1.3651e-01, -1.705e-01, 1.4245e-01, -7.8748e-02, 2.7723e-02, -5.2526e-03, -2.527e-05, 3.0053e-04, -8.5342e-05, 1.2787e-05, -1.1352e-06, 5.6651e-08, -1.2329e-09),
    12: (-16.821, -7.2814e-02, 1.3846e-02, 3.1226e-03, -3.7139e-03, 1.6591e-03, -4.7048e-04, 9.2608e-05, -1.3025e-05, 1.3172e-06, -9.4949e-08, 4.7572e-09, -1.5736e-10, 3.0895e-12, -2.7268e-14),
    13: (-4.1905, -4.1414e-02, 1.1426e-02, -2.3057e-03, 3.5016e-04, -5.2052e-05, 9.8103e-06, -1.8253e-06, 2.5572e-07, -2.5068e-08, 1.6968e-09, -7.8009e-11, 2.3328e-12, -4.1013e-14, 3.2202e-16),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
