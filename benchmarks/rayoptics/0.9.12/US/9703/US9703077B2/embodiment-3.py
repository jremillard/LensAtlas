"""US9703077B2/embodiment-3: wide-angle lens, 5 elements, 2.9 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.9 / 2.2
HALF_FIELD = 70.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-461.325, 1.168874, (1.622769, 63.4774)),  # 1
    (4.73832, 11.7509, None),
    (6.48606, 1.392589, (1.565, 58)),
    (-7.32845, 0.0, None),
    (0.0, 2.862129, None),  # 5: stop
    (-7.36883, 1.229507, (1.644774, 21.6279)),
    (5.02923, 0.274878, None),
    (8.73381, 3.467115, (1.552112, 57.7131)),
    (-2.98445, 0.05, None),
    (22.51061, 1.191578, (1.565, 58)),  # 10
    (93.14021, 0.5, None),
    (0.0, 0.7, (1.517, 64.13)),
    (0.0, 2.615702, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.860523, -8.56365e-04, 6.95466e-06, 1.92675e-07, -3.99809e-08),
    4: (-2.978028, 1.10979e-03, -4.75809e-06, 1.1131e-06, -9.16243e-07),
    6: (-13.511312, -2.76312e-03, 4.99809e-04, -9.45992e-05, 8.93289e-06),
    7: (0.437916, -1.36797e-02, 1.77065e-04, 2.49097e-04, -3.63432e-05),
    8: (-1.22425, -1.32437e-02, 5.77848e-04, 3.3831e-05, -4.12721e-06),
    9: (-2.105682, -7.34351e-04, -6.7579e-04, 9.35561e-05, -4.62981e-06),
    10: (-1.666697, 3.51652e-03, -1.12313e-04, 1.27819e-05, -7.18537e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
