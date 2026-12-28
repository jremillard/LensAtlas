"""US12372746B2/embodiment-4: wide-angle lens, 5 elements, 2.45 mm, f/2.35. RayOptics 0.9.12.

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
EPD = 2.45 / 2.35
HALF_FIELD = 50.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (1.6184, 0.315, (1.545, 56.1)),
    (5.6481, 0.196, None),
    (-23.9647, 0.424, (1.545, 56.1)),
    (-2.0424, 0.239, None),  # 5
    (-0.9689, 0.23, (1.669, 19.5)),
    (-1.4232, -0.094, None),
    (0.0, 0.138, None),
    (-3.3364, 0.392, (1.588, 32.3)),
    (-15.2907, 0.127, None),  # 10
    (0.7394, 0.649, (1.544, 56)),
    (0.7702, 0.466, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (1.44339, -1.40001323e-01, 1.64358581e-01, -2.67030493e+00, 8.00217185e+00, -1.17867891e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (24.402, -1.86033752e-01, -6.10246732e-01, 8.38640023e-01, -3.48569907e+00, 2.83440793e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (49.4893, -2.59059953e-01, -4.97420171e-01, 1.69841558e-01, -4.86654253e+00, 7.82008881e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-9.16481, -4.96720866e-01, 5.71533564e-01, -3.27944191e+00, 6.30904421e+00, -5.01265022e+00, 1.421055e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.32782, -1.37961837e+00, 7.8440128e+00, -3.21049284e+01, 8.25885638e+01, -1.21227862e+02, 9.29381497e+01, -2.86212642e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-4.78396, 3.00454203e-01, -2.45024182e+00, 4.69890173e+00, -3.16071848e+00, -1.11787167e-01, 6.46153347e-01, 6.46920563e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-4.32491, 2.54357434e+00, -1.16928598e+01, 3.8659952e+01, -9.51686376e+01, 1.68535366e+02, -2.1080185e+02, 1.82880933e+02, -1.06820826e+02, 3.97476608e+01, -8.43528649e+00, 7.70105251e-01, 0.0, 0.0, 0.0),
    10: (29.5016, -2.68536154e-01, 2.99552042e+00, -7.50449029e+00, 7.30764566e+00, 2.66702656e+00, -1.64978673e+01, 2.25386035e+01, -1.77232057e+01, 9.02639626e+00, -3.02878241e+00, 6.48004163e-01, -8.02290856e-02, 4.37701649e-03, 0.0),
    11: (-4.2527, -5.29780566e-01, 1.15769582e+00, -2.0909434e+00, 2.56974686e+00, -2.22685526e+00, 1.3757821e+00, -5.99582488e-01, 1.81320214e-01, -3.70782424e-02, 4.88192972e-03, -3.73194872e-04, 1.25786513e-05, 0.0, 0.0),
    12: (-1.26064, -7.86960971e-01, 1.15418916e+00, -1.379247e+00, 1.21864584e+00, -7.7223487e-01, 3.42844835e-01, -1.01832685e-01, 1.75897887e-02, -5.43661245e-04, -5.33205387e-04, 1.40353013e-04, -1.73897387e-05, 1.12589746e-06, -3.06048943e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
