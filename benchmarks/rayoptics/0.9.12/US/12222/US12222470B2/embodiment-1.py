"""US12222470B2/embodiment-1: miniature camera lens, 6 elements, 3.367 mm, f/2.74. RayOptics
0.9.12.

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
EPD = 3.367 / 2.74
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.098, None),  # 1: stop
    (1.563, 0.434, (1.5352, 56.09)),
    (8.247, 0.363, None),
    (10.641, 0.3, (1.6713, 19.24)),
    (2.943, 0.147, None),  # 5
    (5.33, 0.42, (1.5352, 56.09)),
    (159.879, 0.135, None),
    (-1.668, 0.3, (1.6713, 19.24)),
    (-2.099, 0.078, None),
    (2.055, 0.44, (1.5441, 49.05)),  # 10
    (-334.143, 0.238, None),
    (1.361, 0.377, (1.5658, 37.14)),
    (0.75, 0.257, None),
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.61, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.9948e-02, -1.0474e-01, 1.4426e+00, -1.6835e+01, 1.1068e+02, -4.4106e+02, 1.0421e+03, -1.3439e+03, 7.2788e+02),
    3: (0.0, -8.7235e-02, 1.2488e-02, -1.167e+00, 8.0952e+00, -3.9036e+01, 1.197e+02, -2.2592e+02, 2.3787e+02, -1.0649e+02),
    4: (0.0, -1.8591e-01, 1.9301e-01, -1.7021e+00, 6.8204e+00, -1.6366e+01, 2.192e+01, -1.3081e+01, 8.3829e-01, 1.4144e+00),
    5: (0.0, -1.7987e-01, 3.4499e-01, -6.9351e-01, -3.4387e-01, 6.246e+00, -1.6295e+01, 2.1391e+01, -1.3763e+01, 3.535e+00),
    6: (0.0, -1.9464e-01, -2.398e-01, 3.2711e+00, -1.3962e+01, 3.3298e+01, -4.7715e+01, 4.032e+01, -1.8321e+01, 3.403e+00),
    7: (0.0, -2.647e-01, 2.5014e-02, 1.3705e+00, -5.0848e+00, 1.0522e+01, -1.3917e+01, 1.1575e+01, -5.4634e+00, 1.1049e+00),
    8: (0.036311, -2.6188e-01, 2.2324e+00, -7.4808e+00, 1.6939e+01, -2.5431e+01, 2.4686e+01, -1.4792e+01, 4.949e+00, -7.0532e-01),
    9: (0.15583, -3.7337e-01, 1.7222e+00, -4.5159e+00, 7.9974e+00, -9.2264e+00, 6.8331e+00, -3.1181e+00, 7.9465e-01, -8.6397e-02),
    10: (-4.4305, 1.4922e-01, -4.349e-01, 4.6992e-01, -2.3449e-01, -1.4192e-02, 6.9992e-02, -3.1009e-02, 5.8214e-03, -4.1272e-04),
    11: (30.0, 4.86e-01, -1.1543e+00, 1.5119e+00, -1.2402e+00, 6.5024e-01, -2.1858e-01, 4.5682e-02, -5.3992e-03, 2.7482e-04),
    12: (-11.3, -3.0155e-01, -3.7251e-02, 2.4232e-01, -1.6645e-01, 5.4991e-02, -9.7312e-03, 8.5251e-04, -2.3362e-05, -8.2677e-07),
    13: (-4.5569, -2.6586e-01, 1.9957e-01, -9.9586e-02, 3.1277e-02, -5.0887e-03, 1.891e-05, 1.4095e-04, -2.1706e-05, 1.0713e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
