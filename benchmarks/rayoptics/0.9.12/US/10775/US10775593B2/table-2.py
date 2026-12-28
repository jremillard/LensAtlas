"""US10775593B2/table-2: miniature camera lens, 5 elements, 3.545 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 3.545 / 1.7
HALF_FIELD = 41.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.404, None),  # 1: stop
    (1.393, 0.591, (1.5441, 56.12)),
    (5.281, 0.088, None),
    (56.048, 0.145, (1.847, 23.8)),
    (7.687, 0.44, None),  # 5
    (-8.5, 0.162, (2.024, 20.41)),
    (-10.017, 0.271, None),
    (-5.209, 0.927, (1.5441, 56.12)),
    (-1.055, 0.409, None),
    (-3.417, 0.368, (1.5352, 56.12)),  # 10
    (1.691, 0.345, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.527, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.028359, -9.3073e-03, 7.0339e-02, -2.0042e-01, 3.4992e-01, -3.8483e-01, 2.5511e-01, -8.5458e-02),
    3: (-49.67, -5.3259e-05, -1.5592e-01, 6.5302e-01, -1.3708e+00, 1.6481e+00, -1.0831e+00, 2.9039e-01),
    4: (99.262, 4.4577e-03, 1.1755e-01, -2.6995e-02, -6.1165e-02, 7.6007e-02, -1.121e-02, -1.1773e-02),
    5: (51.118, 6.9402e-03, 6.6155e-01, -3.1896e+00, 9.8188e+00, -1.704e+01, 1.5564e+01, -5.83e+00),
    6: (89.693, -1.9974e-01, 3.2743e-01, -1.7652e+00, 5.5268e+00, -1.0149e+01, 9.8174e+00, -3.7779e+00),
    7: (60.475, -1.4955e-01, -1.6676e-02, 1.5042e-01, -3.8833e-01, 4.4046e-01, -1.7824e-01, 1.604e-02),
    8: (6.0614, -7.6357e-02, 7.1409e-02, -7.4963e-02, 6.0451e-02, -2.3894e-02, 4.3796e-03, -2.8409e-04),
    9: (-0.84423, 1.4336e-01, -1.3785e-01, 1.0556e-01, -4.3144e-02, 1.0729e-02, -1.5337e-03, 8.6578e-05),
    10: (-10.402, -7.5184e-02, 2.7208e-02, -3.2657e-03, 2.4385e-04, -5.5453e-05, 9.4071e-06, -5.2616e-07),
    11: (-10.839, -5.9307e-02, 2.3382e-02, -7.9781e-03, 1.761e-03, -2.4027e-04, 1.8795e-05, -6.3318e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
