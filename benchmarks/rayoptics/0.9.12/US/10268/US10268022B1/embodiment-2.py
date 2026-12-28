"""US10268022B1/embodiment-2: miniature camera lens, 7 elements, 3.95 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.95 / 2.05
HALF_FIELD = 37.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (3.814, 0.18, (1.6713, 19.24)),
    (2.548, 0.102, None),
    (3.231, 0.575, (1.5445, 55.99)),
    (-13.125, 0.03, None),  # 5
    (3.547, 0.304, (1.6713, 19.24)),
    (3.661, 0.492, None),
    (10.141, 0.48, (1.8211, 24.06)),
    (4.782, 0.351, None),
    (-9.873, 1.049, (1.5352, 56.12)),  # 10
    (-1.039, 0.02, None),
    (7.67, 0.516, (1.5352, 56.12)),
    (4.852, 0.1, None),
    (4.967, 0.374, (1.5352, 56.12)),
    (1.113, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13838, -2.4334e-02, -1.0112e-02, 6.5882e-03, 5.117e-03, -7.1469e-03, 3.1132e-03, 0.0),
    3: (-1.4308, -1.1193e-02, -2.6884e-03, 3.2625e-03, 1.1245e-03, -2.7368e-03, 6.5571e-03, 0.0),
    4: (-4.5519, -1.2242e-02, -1.6413e-02, -1.9836e-02, -4.9202e-03, 6.3946e-03, -6.7241e-03, 0.0),
    5: (134.36, -6.1214e-02, -1.8112e-02, -5.6247e-03, -1.2121e-03, 8.8777e-04, -2.5403e-03, -6.9736e-05),
    6: (0.0, -6.7295e-04, 7.7707e-03, 3.2124e-03, -4.8276e-03, 1.7701e-05, 1.7295e-04, -3.6178e-04),
    7: (0.0, -2.5531e-04, 1.3829e-02, 3.832e-03, -1.9903e-03, -3.9229e-03, 3.0958e-04, -7.4762e-04),
    8: (18.51, -1.0623e-01, -9.8341e-03, -1.0104e-02, 5.7514e-03, 5.7401e-03, 8.0081e-04, -2.4575e-03),
    9: (8.3725, -7.1548e-02, -6.3801e-03, 2.3486e-04, -6.5661e-04, -1.0261e-04, 0.0, 0.0),
    10: (-9.7497, 2.5138e-03, 1.5547e-02, -8.0683e-03, -2.7868e-04, 4.1459e-04, 0.0, 0.0),
    11: (-2.926, -6.8875e-02, 1.9016e-02, -1.6612e-03, 6.1005e-04, 0.0, 0.0, 0.0),
    12: (8.4763, -2.2947e-02, 1.4749e-03, 7.4614e-05, -1.5525e-05, 0.0, 0.0, 0.0),
    13: (-0.74109, -1.4252e-03, -4.5696e-05, -1.0021e-05, -1.46e-06, 0.0, 0.0, 0.0),
    14: (-0.65181, 2.7737e-04, -2.0086e-04, -1.2266e-05, 8.8248e-07, 0.0, 0.0, 0.0),
    15: (-4.7637, -9.8315e-03, 1.9717e-03, -2.1111e-04, 7.7554e-06, 0.0, 0.0, 0.0),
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
