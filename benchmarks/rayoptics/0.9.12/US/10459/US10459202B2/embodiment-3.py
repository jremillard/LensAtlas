"""US10459202B2/embodiment-3: miniature camera lens, 7 elements, 4.024 mm, f/2.05. RayOptics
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
EPD = 4.024 / 2.05
HALF_FIELD = 37.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.861, 0.18, (1.7174, 29.5)),
    (1.443, 0.187, None),
    (2.034, 0.575, (1.5445, 55.99)),
    (20.11, 0.03, None),  # 5
    (7.829, 0.304, (1.8211, 24.06)),
    (7.613, 0.419, None),
    (12.879, 0.43, (1.6713, 19.24)),
    (4.374, 0.351, None),
    (-9.799, 1.049, (1.5352, 56.12)),  # 10
    (-1.121, 0.02, None),
    (7.602, 0.472, (1.5352, 56.12)),
    (3.254, 0.1, None),
    (3.656, 0.503, (1.5352, 56.12)),
    (1.383, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.358, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1433, -3.3921e-02, 3.6708e-03, 1.1011e-02, 1.3254e-03, -7.2217e-03, 4.1023e-03, 0.0),
    3: (-1.9759, -1.2046e-02, 2.2795e-05, 1.4073e-02, 6.4461e-03, -1.1365e-02, 5.4536e-03, 0.0),
    4: (-2.9614, -1.1859e-02, -2.4026e-02, -2.166e-02, -4.8708e-03, 8.6948e-03, -1.2485e-02, 0.0),
    5: (0.0, -8.2538e-02, -2.0694e-02, -1.2728e-02, 2.1983e-03, 2.3034e-03, -4.0991e-03, -4.4962e-05),
    6: (0.0, -1.6577e-03, 8.3551e-03, 9.5808e-03, -2.8189e-03, 1.4817e-04, 5.0534e-04, -1.9513e-04),
    7: (0.0, 7.8509e-03, 1.4499e-02, 2.7794e-03, -1.1531e-03, -2.1162e-03, 1.7414e-03, 9.092e-05),
    8: (-52.563, -1.1268e-01, -9.097e-03, -1.2748e-02, 9.6815e-03, 8.2351e-03, 1.7519e-03, -1.8599e-03),
    9: (7.3591, -7.522e-02, -5.8295e-03, 3.4193e-04, -8.9691e-04, 4.8793e-04, 0.0, 0.0),
    10: (11.828, 2.8886e-04, 1.5379e-02, -8.7906e-03, -8.6818e-05, 4.1899e-04, 0.0, 0.0),
    11: (-2.959, -6.7223e-02, 1.912e-02, -2.013e-03, 6.5188e-04, 0.0, 0.0, 0.0),
    12: (6.3019, -1.6857e-02, 2.5475e-03, 8.4858e-05, -6.9457e-05, 0.0, 0.0, 0.0),
    13: (-1.8081, -2.4783e-03, -1.884e-04, -4.7138e-05, -1.7765e-05, 0.0, 0.0, 0.0),
    14: (-0.76899, -1.7535e-04, -2.4021e-04, -2.4218e-05, 3.1421e-06, 0.0, 0.0, 0.0),
    15: (-5.9801, -9.8248e-03, 2.2341e-03, -1.8083e-04, 1.1494e-05, 0.0, 0.0, 0.0),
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
