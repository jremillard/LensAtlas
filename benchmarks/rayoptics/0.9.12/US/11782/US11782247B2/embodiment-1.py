"""US11782247B2/embodiment-1: miniature camera lens, 5 elements, 3.592 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.592 / 2
HALF_FIELD = 38.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.32, None),  # 1: stop
    (1.251, 0.615, (1.5445, 55.99)),
    (9.368, 0.061, None),
    (-26.151, 0.225, (1.6614, 20.41)),
    (4.845, 0.289, None),  # 5
    (13.276, 0.273, (1.6614, 20.41)),
    (10.572, 0.278, None),
    (-5.523, 0.904, (1.5445, 55.99)),
    (-1.064, 0.312, None),
    (-1.864, 0.292, (1.5352, 56.09)),  # 10
    (2.054, 0.357, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.399, -2.9805e-02, 1.688e-02, -6.9213e-02, -3.5706e-02, 6.4931e-02, 7.3217e-02, -1.834e-01),
    3: (-71.869, -8.015e-02, 3.6154e-01, -9.0927e-01, 9.6807e-01, 3.5487e-01, -2.0579e+00, 1.351e+00),
    4: (-128.75, -6.9272e-02, 7.5108e-01, -2.6852e+00, 6.4262e+00, -8.9653e+00, 6.2401e+00, -1.5465e+00),
    5: (27.806, -2.1185e-02, 5.419e-01, -2.66e+00, 9.6992e+00, -2.089e+01, 2.4486e+01, -1.212e+01),
    6: (138.03, -2.9463e-01, 4.9876e-01, -4.5752e+00, 1.9908e+01, -4.7479e+01, 5.8904e+01, -3.0118e+01),
    7: (113.36, -2.1449e-01, 2.8685e-02, -3.3741e-01, 1.2419e+00, -2.161e+00, 2.0126e+00, 7.3268e-01),
    8: (-45.138, -8.8937e-02, 3.6288e-02, -5.1507e-02, 2.7321e-02, 8.1813e-03, 6.7466e-03, -7.0116e-03),
    9: (-0.97045, 2.2897e-01, -2.2548e-01, 2.2464e-01, -1.183e-01, 3.1201e-02, -3.6272e-03, 9.5881e-05),
    10: (-11.316, -1.3132e-01, 8.4316e-02, -2.5724e-02, 5.648e-03, -1.0178e-03, 1.2474e-04, -6.8909e-06),
    11: (-17.309, 9.5265e-02, 5.4348e-02, -2.6509e-02, 8.2786e-03, -1.6308e-03, 1.7993e-04, -8.1788e-06),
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
