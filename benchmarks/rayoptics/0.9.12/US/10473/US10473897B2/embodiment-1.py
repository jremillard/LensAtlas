"""US10473897B2/embodiment-1: miniature camera lens, 7 elements, 3.834 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.834 / 2.2
HALF_FIELD = 38.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.219, 0.2, (1.6713, 19.24)),
    (1.703, 0.202, None),
    (2.078, 0.469, (1.5445, 55.99)),
    (-78.497, 0.03, None),  # 5
    (2.666, 0.216, (1.9459, 17.98)),
    (2.555, 0.491, None),
    (6.874, 0.503, (1.6713, 19.24)),
    (4.053, 0.235, None),
    (-4.175, 1.019, (1.5352, 56.09)),  # 10
    (-0.91, 0.02, None),
    (20.993, 0.43, (1.7292, 54.67)),
    (8.814, 0.266, None),
    (7.1, 0.21, (1.5388, 56.07)),
    (0.98, 0.577, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.9075, -6.0835e-02, -7.1137e-02, 1.8e-01, -1.3222e-01, -7.8738e-02, 1.619e-01, -6.7664e-02),
    3: (-3.6941, -6.335e-02, -7.8052e-02, 1.9875e-01, -1.3801e-01, -6.3222e-02, 7.5687e-02, -1.4957e-02),
    4: (-4.3965, 3.9513e-02, -8.9263e-02, 9.0371e-02, 3.2155e-02, -1.3597e-01, 1.2514e-02, -1.0981e-02),
    5: (-99.855, -2.7364e-02, -8.2433e-02, 2.1623e-01, -1.1166e-01, -1.9204e-01, 6.4276e-02, 5.0446e-02),
    6: (0.0, -4.9573e-02, 2.7399e-02, 4.8965e-02, -1.7986e-02, -4.0508e-02, -1.1511e-01, 1.2174e-01),
    7: (0.0, -6.423e-02, 4.3529e-02, -4.0805e-02, 8.0495e-02, -5.6765e-02, -1.4983e-01, 1.3353e-01),
    8: (-87.088, -1.2691e-01, -2.6544e-02, -3.7482e-02, 1.9448e-02, 2.1218e-02, -1.9316e-02, -1.7449e-02),
    9: (4.9783, -9.6482e-02, 9.6065e-04, 2.7212e-03, 9.3767e-04, 2.0564e-03, -1.0636e-03, -1.0945e-04),
    10: (0.040756, 1.5506e-02, 2.431e-02, -8.6234e-03, -1.2531e-04, 9.4599e-04, 7.9801e-06, -1.548e-04),
    11: (-3.0378, -7.443e-02, 3.1617e-02, -1.0895e-03, -5.31e-04, -9.5737e-05, -2.0989e-05, 1.4337e-05),
    12: (73.396, -4.5101e-03, 3.3238e-04, -8.9935e-05, -1.9931e-04, 2.3219e-05, 5.7107e-06, -1.2217e-06),
    13: (2.9398, -1.8892e-03, 5.6974e-05, -5.3661e-05, 1.9217e-06, 1.3715e-06, 1.8374e-08, -2.9201e-08),
    14: (-27.232, -1.1227e-02, -5.1666e-04, 8.8904e-05, 1.3367e-05, 8.2438e-07, -4.1208e-08, -7.3248e-10),
    15: (-5.7272, -2.4767e-02, 3.5377e-03, -4.7508e-04, 1.5285e-05, 5.1862e-07, 1.28e-07, -3.9721e-08),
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
