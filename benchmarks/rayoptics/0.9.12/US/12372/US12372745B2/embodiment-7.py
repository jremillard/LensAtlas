"""US12372745B2/embodiment-7: wide-angle lens, 5 elements, 1.683 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 404.0
STOP = 3
EPD = 1.683 / 2
HALF_FIELD = 57.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.769, 0.3, (1.826, 54.14)),  # 1
    (4.39, 0.222, None),
    (0.0, -0.033, None),  # 3: stop
    (3.408, 0.811, (1.544, 56.114)),
    (-0.887, 0.119, None),  # 5
    (2.171, 0.24, (1.64, 23.53)),
    (1.092, 0.275, None),
    (-2.133, 0.785, (1.544, 56.114)),
    (-0.705, 0.1, None),
    (0.992, 0.3, (1.636, 23.785)),  # 10
    (0.543, 0.408, None),
    (0.0, 0.212, (1.517, 64.167)),
    (0.0, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (6.5709, 5.821e-01, -9.856e-01, 2.1518e+00, -5.8552e+00, 1.5485e+01, -3.3147e+01, 4.8735e+01, -4.1432e+01, 1.5086e+01),
    2: (60.291, 8.9799e-01, 3.0305e-01, -2.7213e+01, 3.8132e+02, -3.0793e+03, 1.5533e+04, -4.8324e+04, 8.5153e+04, -6.514e+04),
    4: (16.295, 2.1972e-01, -9.0711e-01, -1.3551e+01, 4.1645e+02, -5.3906e+03, 3.8338e+04, -1.5556e+05, 3.3859e+05, -3.0774e+05),
    5: (-1.9388, -6.9293e-01, 4.566e+00, -3.8636e+01, 2.3374e+02, -9.622e+02, 2.5503e+03, -4.1467e+03, 3.7637e+03, -1.4662e+03),
    6: (-99.0, -5.2944e-02, -4.3544e+00, 4.0222e+01, -2.3313e+02, 8.7618e+02, -2.1266e+03, 3.195e+03, -2.6847e+03, 9.596e+02),
    7: (-8.2954, -1.6759e-01, -3.328e-01, 6.1703e+00, -3.3971e+01, 1.0467e+02, -1.9585e+02, 2.1974e+02, -1.3533e+02, 3.4937e+01),
    8: (-30.172, 4.8474e-03, 1.7627e-01, -1.8605e+00, 1.397e+01, -5.1121e+01, 1.0577e+02, -1.2669e+02, 8.2089e+01, -2.2324e+01),
    9: (-1.3399, 2.4358e-01, -7.9806e-01, 4.661e-01, 4.7011e+00, -1.8191e+01, 3.2642e+01, -3.2701e+01, 1.775e+01, -4.067e+00),
    10: (-5.7211, -1.126e-01, -1.5632e+00, 4.9647e+00, -7.7393e+00, 6.0947e+00, -1.6586e+00, -8.0352e-01, 6.5611e-01, -1.2504e-01),
    11: (-1.6808, -1.2541e+00, 2.3725e+00, -3.0873e+00, 2.6953e+00, -1.5844e+00, 6.2079e-01, -1.5586e-01, 2.2699e-02, -1.4565e-03),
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
