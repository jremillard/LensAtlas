"""US12372745B2/embodiment-2: wide-angle lens, 5 elements, 2.034 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 2.034 / 2.29
HALF_FIELD = 52.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.716, 0.3, (1.534, 55.77)),  # 1
    (5.516, 0.274, None),
    (0.0, -0.031, None),  # 3: stop
    (2.936, 0.742, (1.544, 56.114)),
    (-1.132, 0.128, None),  # 5
    (2.475, 0.24, (1.727, 23.51)),
    (1.321, 0.438, None),
    (-2.131, 0.683, (1.544, 56.114)),
    (-0.748, 0.245, None),
    (1.106, 0.249, (1.636, 23.785)),  # 10
    (0.588, 0.403, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (11.267, 5.7566e-01, -1.0234e+00, 2.1987e+00, -4.2342e+00, 3.9438e+00, 2.8497e+00, -1.1459e+01, 1.114013e+01, -3.8003e+00),
    2: (52.07, 9.4591e-01, -1.0033e+00, -6.1619e+00, 1.4033e+02, -1.2006e+03, 5.6856e+03, -1.5507e+04, 2.2737e+04, -1.3851e+04),
    4: (12.364, 1.7339e-01, -1.496e+00, 1.9022e+01, -2.5319e+02, 2.2119e+03, -1.2663e+04, 4.5042e+04, -8.9704e+04, 7.5996e+04),
    5: (-2.7267, -3.8583e-01, 1.0441e+00, -6.8863e+00, 3.2727e+01, -1.3472e+02, 3.9588e+02, -7.309e+02, 7.4392e+02, -3.1968e+02),
    6: (-52.718, -1.5027e-01, -4.2986e-01, 2.5258e+00, -1.6794e+01, 6.5889e+01, -1.6598e+02, 2.6763e+02, -2.4935e+02, 1.0172e+02),
    7: (-7.1671, -1.4643e-01, 2.4504e-01, 3.7233e-02, -4.2494e+00, 1.7291e+01, -3.5859e+01, 4.3595e+01, -2.9701e+01, 8.8308e+00),
    8: (-11.728, -3.9625e-03, -1.8291e-01, 7.0218e-01, -5.6064e-02, -2.3756e+00, 5.1602e+00, -5.8016e+00, 3.5473e+00, -9.2869e-01),
    9: (-1.4332, 3.1003e-01, -1.4448e+00, 4.0767e+00, -8.4157e+00, 1.2785e+01, -1.3564e+01, 9.5834e+00, -3.9863e+00, 7.1861e-01),
    10: (-3.7645, -1.8561e-01, -1.0105e+00, 3.0818e+00, -4.7208e+00, 4.4249e+00, -2.6215e+00, 9.5459e-01, -1.9447e-01, 1.694e-02),
    11: (-1.5923, -9.0565e-01, 1.1998e+00, -1.1013e+00, 6.897e-01, -2.908e-01, 8.0281e-02, -1.3772e-02, 1.3141e-03, -5.209e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
