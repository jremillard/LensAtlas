"""US8817390B2/embodiment-6: miniature camera lens, 4 elements, 2.121 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 2.121 / 2.41
HALF_FIELD = 37.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.00776751, None),  # 1: stop
    (1.469, 0.542, (1.534622, 56.1603)),
    (-1.3409, 0.155, None),
    (-0.8873, 0.27, (1.61422, 25.5765)),
    (-11.4478, 0.127, None),  # 5
    (-4.8349, 0.552, (1.544135, 55.9763)),
    (-0.4297, 0.02, None),
    (-5.4294, 0.329, (1.534622, 56.1603)),
    (0.5369, 0.3, None),
    (0.0, 0.3, (1.514798, 54.1983)),  # 10
    (0.0, 0.4077, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2, -2.873e-01, 2.697e+00, -3.011e+01, 1.165e+02, -2.258e+02, 0.0, 0.0),
    3: (-2.55, -8.582e-01, -3.02e-01, 8.824e-01, -3.917e+00, -4.25e+00, 0.0, 0.0),
    4: (0.01, -4.147e-01, -4.136e+00, 3.707e+01, -1.071e+02, 1.218e+02, 0.0, 0.0),
    5: (-390.0, -2.207e-01, 1.19e+00, -1.235e+01, 4.705e+01, -7.913e+01, 5.133e+01, 0.0),
    6: (-155.0, -8.23e-02, 1.543e+00, -1.018e+01, 2.321e+01, -2.487e+01, 1.277e+01, -4.992e-01),
    7: (-3.9, -7.161e-01, 2.924e+00, -6.898e+00, 1.146e+01, -9.341e+00, -3.481e-01, 4.531e+00),
    8: (0.0, 1.02e-01, -1.271e+00, 2.453e+00, -1.681e+00, 0.0, 0.0, 0.0),
    9: (-7.7, -4.491e-01, 7.841e-01, -1.53e+00, 2.141e+00, -1.815e+00, 8.12e-01, -1.503e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
