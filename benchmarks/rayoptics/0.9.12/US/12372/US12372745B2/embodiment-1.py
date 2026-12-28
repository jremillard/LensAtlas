"""US12372745B2/embodiment-1: wide-angle lens, 5 elements, 1.863 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.863 / 2.2
HALF_FIELD = 53.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.758, 0.3, (1.811, 52.52)),  # 1
    (4.773, 0.235, None),
    (0.0, -0.029, None),  # 3: stop
    (3.313, 0.718, (1.544, 56.114)),
    (-1.047, 0.247, None),  # 5
    (2.069, 0.24, (1.64, 23.53)),
    (1.206, 0.335, None),
    (-2.429, 0.736, (1.544, 56.114)),
    (-0.745, 0.226, None),
    (1.192, 0.3, (1.636, 23.785)),  # 10
    (0.592, 0.355, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (17.87, 5.7846e-01, -1.1477e+00, 3.6296e+00, -1.4087e+01, 4.2558e+01, -8.6486e+01, 1.0911e+02, -7.6749e+01, 2.3019e+01),
    2: (62.164, 9.1644e-01, -7.789e-01, -8.3085e+00, 1.7799e+02, -1.7318e+03, 9.8614e+03, -3.3051e+04, 5.9823e+04, -4.4734e+04),
    4: (14.856, 2.4198e-01, -1.9505e+00, 1.6006e+01, -1.0243e+02, 2.2025e+02, 5.2888e+02, -2.3327e+03, -1.9071e+03, 1.0459e+04),
    5: (-2.024, -4.2791e-01, 4.2692e-01, 2.2733e+00, -4.9987e+01, 3.4023e+02, -1.3032e+03, 2.9043e+03, -3.4959e+03, 1.7468e+03),
    6: (-53.76, -2.934e-02, -1.7515e+00, 6.8262e+00, -7.6453e+00, -5.7247e+01, 2.8948e+02, -6.0667e+02, 6.3396e+02, -2.6995e+02),
    7: (-7.483, -1.7207e-01, 4.8356e-01, -2.0573e+00, 8.8904e+00, -2.8453e+01, 5.7748e+01, -7.0571e+01, 4.783e+01, -1.3864e+01),
    8: (-15.513, 3.246e-02, -4.5995e-01, 2.2251e+00, -4.7901e+00, 6.7066e+00, -5.035e+00, -9.5663e-02, 2.79e+00, -1.2973e+00),
    9: (-1.3904, 2.8161e-01, -1.3744e+00, 4.244e+00, -1.0456e+01, 1.9547e+01, -2.5272e+01, 2.0874e+01, -9.6506e+00, 1.8643e+00),
    10: (-4.669, -1.8839e-01, -7.9976e-01, 1.8925e+00, -1.7685e+00, 2.5056e-01, 9.086e-01, -8.0578e-01, 2.8372e-01, -3.7717e-02),
    11: (-1.6062, -8.9673e-01, 1.1768e+00, -1.0675e+00, 6.7768e-01, -3.0976e-01, 1.0285e-01, -2.3721e-02, 3.345e-03, -2.123e-04),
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
