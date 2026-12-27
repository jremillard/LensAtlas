"""US11803036B2/embodiment-1: wide-angle lens, 6 elements, 3.252 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.252 / 2.24
HALF_FIELD = 54.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.646, None),  # 1: stop
    (8.165, 0.29, (1.5346, 55.69)),
    (2.622, 0.46, None),
    (3.255, 0.86, (1.5444, 55.82)),
    (-3.801, 0.315, None),  # 5
    (5.705, 0.262, (1.67, 19.39)),
    (3.114, 0.196, None),
    (177.161, 1.08, (1.5444, 55.82)),
    (-1.446, 0.119, None),
    (3.672, 0.34, (1.67, 19.39)),  # 10
    (2.031, 0.539, None),
    (1.539, 0.42, (1.5444, 55.82)),
    (0.921, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.487, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-30.679, 1.9228e-01, -1.1912e-01, -1.1322e-02, 4.7745e-01, -1.2314e+00, 1.6098e+00, -1.1824e+00, 4.6203e-01, -7.4847e-02),
    3: (3.4842, 2.5792e-01, 5.1219e-01, -7.2201e+00, 4.5366e+01, -1.6264e+02, 3.524e+02, -4.5569e+02, 3.2409e+02, -9.7708e+01),
    4: (1.2885, 1.7309e-02, -8.8716e-02, 1.1579e+00, -8.073e+00, 3.0433e+01, -6.8162e+01, 9.0124e+01, -6.5162e+01, 1.9905e+01),
    5: (9.9942, -8.3633e-02, -3.4914e-01, 2.7085e+00, -1.1565e+01, 2.9413e+01, -4.6009e+01, 4.336e+01, -2.2586e+01, 4.9953e+00),
    6: (-85.334, -4.3967e-01, 1.5139e+00, -6.2625e+00, 1.6569e+01, -2.8921e+01, 3.3287e+01, -2.4312e+01, 1.0204e+01, -1.8655e+00),
    7: (-99.124, -2.1878e-01, 8.8396e-01, -3.1977e+00, 6.8844e+00, -9.4182e+00, 8.3598e+00, -4.6622e+00, 1.48e+00, -2.0284e-01),
    8: (112.89, -2.6874e-01, 9.8509e-01, -2.0271e+00, 2.6134e+00, -2.1719e+00, 1.1694e+00, -3.9587e-01, 7.6675e-02, -6.5042e-03),
    9: (-0.90813, -4.1695e-02, 2.9233e-01, -6.0902e-01, 7.4883e-01, -5.8633e-01, 2.9407e-01, -8.9843e-02, 1.5042e-02, -1.0513e-03),
    10: (0.39991, 2.076e-02, -6.3737e-02, -3.1258e-02, 5.3016e-02, -2.2349e-02, 9.1108e-04, 1.7567e-03, -4.4696e-04, 3.3308e-05),
    11: (-2.1687, 2.4303e-02, -1.5348e-01, 1.1886e-01, -5.279e-02, 1.4809e-02, -2.6543e-03, 2.9562e-04, -1.8578e-05, 4.9754e-07),
    12: (-10.597, -1.2963e-01, -5.5949e-02, 6.8249e-02, -2.5e-02, 4.7991e-03, -5.1807e-04, 2.9364e-05, -6.2516e-07, -4.5705e-09),
    13: (-4.1672, -1.25e-01, 3.5754e-02, -2.3591e-03, -1.6564e-03, 6.2914e-04, -1.0897e-04, 1.0429e-05, -5.2871e-07, 1.1072e-08),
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
