"""US11933947B2/embodiment-6: miniature camera lens, 8 elements, 5.29 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 5.29 / 1.44
HALF_FIELD = 23.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.875, 0.98, (1.545, 56.1)),  # 1
    (3.487, 0.03, None),
    (3.167, 0.758, (1.545, 56.1)),
    (-28.233, 0.056, None),
    (0.0, 0.016, None),  # 5: stop
    (8.835, 0.16, (1.669, 19.5)),
    (3.032, 0.247, None),
    (6.128, 0.2, (1.639, 23.5)),
    (3.033, 0.44, None),
    (4.67, 0.174, (1.65, 21.5)),  # 10
    (7.514, 0.15, None),
    (86.072, 0.283, (1.672, 18.8)),
    (-63.851, 0.653, None),
    (1.983, 0.25, (1.544, 55.9)),
    (1.108, 0.228, None),  # 15
    (-77.715, 0.441, (1.688, 18.7)),
    (-21.842, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.29987, -9.0393e-03, 1.4943e-02, -9.54e-03, 3.1104e-03, -3.9413e-04, 0.0, 0.0, 0.0),
    2: (-0.28667, -3.5745e-03, 6.768e-03, -3.1125e-03, 4.0788e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.16017, -2.7682e-03, 5.3631e-03, -2.3768e-03, 2.41e-04, 0.0, 0.0, 0.0, 0.0),
    4: (89.94, -1.1569e-02, 3.2951e-02, -2.5115e-02, 9.5283e-03, -1.8658e-03, 1.4868e-04, 0.0, 0.0),
    6: (-16.056, -1.1218e-01, 2.2318e-01, -2.3558e-01, 1.3957e-01, -4.1536e-02, 4.9452e-03, 0.0, 0.0),
    7: (-7.6812, -6.9545e-02, 3.0679e-01, -4.3066e-01, 3.5646e-01, -1.7387e-01, 4.419e-02, 0.0, 0.0),
    8: (-13.391, -4.9793e-02, 2.132e-01, -3.2457e-01, 2.0937e-01, -5.4262e-02, 5.9311e-03, 0.0, 0.0),
    9: (2.0407, -7.0119e-02, 7.4146e-02, -1.3825e-02, -2.3542e-01, 3.2231e-01, -1.6462e-01, 2.9398e-02, 0.0),
    10: (-11.843, -7.5137e-02, -8.9966e-02, 1.2466e-01, -2.1807e-01, 4.1894e-02, 1.3178e-01, -6.8777e-02, 0.0),
    11: (-42.685, -1.4123e-01, 3.23e-01, -6.2816e-01, 6.0871e-01, -2.9492e-01, 6.9447e-02, -6.3802e-03, 0.0),
    12: (-50.0, -1.031e-01, 1.657e-01, -7.2489e-02, 6.3589e-03, 4.0891e-03, -9.6065e-04, 0.0, 0.0),
    13: (78.245, -9.5361e-02, 1.1258e-01, -6.3377e-02, 2.3809e-02, -4.6356e-03, 2.9119e-04, 0.0, 0.0),
    14: (-10.796, -3.1062e-01, -1.9264e-02, 1.7837e-01, -1.0037e-01, 1.6696e-02, 1.7146e-03, -5.4247e-04, 0.0),
    15: (-4.682, -2.7419e-01, 1.2752e-01, -2.2808e-02, -3.2557e-03, 1.6441e-03, -2.1007e-04, 1.079e-05, 0.0),
    16: (58.009, -3.3896e-01, 5.2119e-01, -3.7993e-01, 1.5597e-01, -3.7626e-02, 5.1899e-03, -3.6618e-04, 9.577e-06),
    17: (83.614, -4.5239e-01, 5.5455e-01, -3.0923e-01, 8.6629e-02, -9.699e-03, -6.5805e-04, 2.5956e-04, -1.7478e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
