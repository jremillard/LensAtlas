"""US12105266B2/embodiment-3: miniature camera lens, 6 elements, 3.495 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.495 / 1.8
HALF_FIELD = 42.045

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.322, None),  # 1: stop
    (1.365, 0.537, (1.497, 81.66)),
    (5.714, 0.351, None),
    (-7.71, 0.2, (1.67, 19.39)),
    (139.977, 0.107, None),  # 5
    (16.414, 0.256, (1.5444, 55.82)),
    (8.441, 0.06, None),
    (1.966, 0.241, (1.6153, 25.94)),
    (1.718, 0.202, None),
    (40.704, 0.544, (1.5444, 55.82)),  # 10
    (-1.392, 0.507, None),
    (-4.137, 0.322, (1.5346, 55.69)),
    (1.774, 0.283, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.471, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.58827, -1.2646e-02, 3.7994e-01, -2.0651e+00, 7.1611e+00, -1.5823e+01, 2.2274e+01, -1.9359e+01, 9.4746e+00, -2.009e+00),
    3: (21.898, -1.22e-02, -2.0908e-01, 1.6476e+00, -7.9508e+00, 2.2854e+01, -4.0289e+01, 4.2543e+01, -2.4707e+01, 6.058e+00),
    4: (-225.7, -2.5069e-02, -1.1498e+00, 1.1687e+01, -6.2504e+01, 2.071e+02, -4.2993e+02, 5.4248e+02, -3.7951e+02, 1.1272e+02),
    5: (311.69, -9.8896e-02, 1.0127e+00, -9.8283e+00, 5.5276e+01, -1.8379e+02, 3.7733e+02, -4.7073e+02, 3.2748e+02, -9.7217e+01),
    6: (126.42, -3.2586e-02, 9.614e-01, -1.3443e+01, 7.2471e+01, -2.3122e+02, 4.5996e+02, -5.5964e+02, 3.8034e+02, -1.099e+02),
    7: (-470.63, -4.1162e-01, 2.844e+00, -1.3402e+01, 3.7884e+01, -7.1309e+01, 8.9299e+01, -7.1635e+01, 3.3567e+01, -6.9789e+00),
    8: (-64.697, -4.4932e-01, 1.1422e+00, -2.8262e+00, 4.7296e+00, -6.0962e+00, 6.3492e+00, -4.4612e+00, 1.704e+00, -2.5847e-01),
    9: (-44.428, -1.9057e-01, -4.2247e-01, 2.3251e+00, -5.6579e+00, 7.6995e+00, -6.025e+00, 2.7011e+00, -6.4681e-01, 6.4266e-02),
    10: (671.4, -2.0693e-01, 1.1817e-01, 4.1836e-01, -1.2642e+00, 1.451e+00, -8.8283e-01, 3.0536e-01, -5.7383e-02, 4.5899e-03),
    11: (-2.4831, 3.5542e-02, -2.3382e-01, 7.5902e-01, -9.8914e-01, 7.0242e-01, -2.969e-01, 7.4697e-02, -1.0339e-02, 6.067e-04),
    12: (-1.1337, -3.0516e-01, 3.8066e-01, -3.0681e-01, 1.6392e-01, -5.5888e-02, 1.203e-02, -1.5874e-03, 1.1755e-04, -3.7511e-06),
    13: (-14.509, -1.4486e-01, 1.1626e-01, -6.8437e-02, 2.5637e-02, -6.2142e-03, 9.7535e-04, -9.8046e-05, 6.0374e-06, -1.8145e-07),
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
