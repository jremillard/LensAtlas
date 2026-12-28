"""US10281688B1/embodiment-2: miniature camera lens, 7 elements, 3.917 mm, f/2.18. RayOptics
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
EPD = 3.917 / 2.18
HALF_FIELD = 37.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.095, None),  # 1: stop
    (1.262, 0.21, (1.6509, 21.52)),
    (1.013, 0.175, None),
    (1.724, 0.482, (1.5352, 56.09)),
    (10.254, 0.243, None),  # 5
    (3.843, 0.529, (1.5352, 56.09)),
    (9.081, 0.449, None),
    (-2.758, 0.537, (1.8211, 24.06)),
    (-5.101, 0.093, None),
    (-2.867, 0.506, (1.5352, 56.09)),  # 10
    (-0.98, 0.03, None),
    (3.891, 0.276, (1.5352, 56.09)),
    (2.736, 0.05, None),
    (1.47, 0.28, (1.9229, 20.88)),
    (0.925, 0.914, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8105, -4.0268e-02, -4.9434e-02, -2.0228e-02, -6.7404e-02, 6.6544e-02, 1.695e-02, -3.5289e-02),
    3: (-1.8189, -8.548e-03, -1.1076e-01, 5.2372e-03, -3.0042e-02, -9.441e-02, -1.6341e-03, 8.3691e-02),
    4: (-0.47377, -1.8147e-02, 1.8265e-03, 1.3163e-01, -1.0334e-02, -1.2567e-01, -4.8011e-03, 8.7679e-02),
    5: (0.0, -1.222e-01, 1.1533e-01, -3.1336e-03, 1.7959e-01, -1.6611e-02, -3.2389e-02, 9.0882e-02),
    6: (-6.8312, -1.159e-01, -4.6314e-02, 1.0616e-01, -2.3354e-02, 1.9223e-02, 8.0328e-03, 0.0),
    7: (0.0, -5.4069e-02, -7.4353e-02, 3.9084e-02, -1.5479e-03, -1.13e-03, 1.799e-03, 0.0),
    8: (0.6925, -4.5171e-02, -7.6748e-03, 2.1208e-02, -1.0903e-02, 7.0653e-03, -4.2521e-04, 0.0),
    9: (2.9749, -7.3381e-02, 4.2622e-02, -1.3045e-02, 4.7867e-03, -1.9028e-05, -2.0889e-03, 9.8212e-04),
    10: (-1.2565, 1.8219e-02, 2.2091e-02, -4.3238e-03, -2.4876e-03, -7.189e-04, 1.2349e-04, 1.9882e-04),
    11: (-3.6474, -2.482e-02, 3.9375e-02, -5.7824e-03, -6.0622e-04, -1.0697e-04, 2.9994e-05, 1.4623e-05),
    12: (0.0, -2.6653e-02, 7.3096e-04, 3.0558e-04, 2.0945e-05, -8.2808e-06, -2.0248e-07, 0.0),
    13: (-2.0335, -1.5272e-02, -2.4135e-03, 5.2244e-04, -8.5276e-05, -6.0505e-07, 6.7265e-07, 9.208e-08),
    14: (-4.3404, -3.7619e-02, 3.7635e-03, -3.1939e-04, 8.1459e-06, 3.63e-06, -1.5076e-09, -3.8444e-09),
    15: (-4.5676, -3.5494e-02, 3.4294e-03, 2.5896e-05, -1.3437e-05, -4.1819e-07, -2.6362e-08, 3.0066e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
