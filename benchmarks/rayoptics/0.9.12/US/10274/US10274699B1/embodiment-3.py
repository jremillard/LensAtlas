"""US10274699B1/embodiment-3: miniature camera lens, 6 elements, 3.964 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.964 / 2
HALF_FIELD = 41.535

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.674, None),  # 1: stop
    (2.713, 0.489, (1.4181, 42.98)),
    (3.103, 0.073, None),
    (2.271, 0.438, (1.73956, 70)),
    (4.259, 0.355, None),  # 5
    (-67.379, 0.372, (1.66766, 29.35)),
    (-29.895, 0.175, None),
    (-2.813, 0.746, (1.544301, 70)),
    (-1.67, 0.112, None),
    (-4.582, 0.417, (1.58831, 25)),  # 10
    (-6.023, 0.273, None),
    (2.114, 0.737, (1.708438, 28.13)),
    (1.354877, 0.646, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.6199223, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.23688, -1.624565e-02, 7.35675e-03, -1.8211935e-02, 1.37523e-02, -6.716341e-03, 1.663022e-03, 1.3e-04),
    3: (-7.5512, -9.3713016e-02, 2.7066397e-02, 1.7468351e-02, -2.892974e-03, -1.3113596e-02, 1.1441864e-02, 7.5686e-04),
    4: (-4.7963, -8.647208e-03, -2.1200463e-02, 2.0049467e-02, 4.6147594e-02, -7.2228501e-02, 3.7795921e-02, -4.91161e-04),
    5: (13.053, -4.7617121e-02, -4.6547061e-02, -2.560334e-02, 6.9395047e-02, -8.0527753e-02, 3.2177444e-02, -4.589945e-03),
    6: (3428.8, -8.1438022e-02, -5.6457057e-02, -7.5937396e-02, -1.1602466e-02, 2.786089e-02, -6.636213e-03, -1.3745443e-02),
    7: (-702.83, -2.8493153e-02, 6.4192293e-02, -1.5942513e-01, 1.6872759e-01, -9.5505748e-02, 2.0146848e-02, -3.72841e-04),
    8: (2.3304, 1.6041246e-02, 6.1120354e-02, 6.6626699e-02, -6.2070521e-02, -1.2837104e-02, 2.4328602e-02, -5.727761e-03),
    9: (-0.24246, -2.329388e-03, -7.6565489e-02, 1.2991025e-01, -1.004766e-01, 4.0133412e-02, -4.946197e-03, 1.46e-05),
    10: (-21.022, 7.7618494e-02, -2.215519e-01, 3.7510389e-01, -4.5127503e-01, 3.0944625e-01, -1.11e-01, 1.61e-02),
    11: (-11.387, -1.0125734e-01, 2.2255386e-01, -2.7133457e-01, 1.7589134e-01, -6.4656449e-02, 1.2645639e-02, -1.01e-03),
    12: (-24.702, -1.0125734e-01, 3.3015452e-02, -2.421569e-03, -2.22157e-04, 1.74344e-05, 7.14414e-06, -1.2e-06),
    13: (-8.553, -1.3638453e-01, 1.7964628e-02, -3.249023e-03, 3.39e-04, -1.87e-05, 3.71e-07, -4.21e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
