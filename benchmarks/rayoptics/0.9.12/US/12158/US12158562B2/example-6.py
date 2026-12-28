"""US12158562B2/example-6: miniature camera lens, 7 elements, 6.67 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.67 / 1.88
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8642, 0.622, (1.535, 55.69)),  # 1
    (4.9569, 0.1575, None),
    (0.0, 0.0152, None),  # 3: stop
    (5.0407, 0.63, (1.535, 55.69)),
    (-50.4417, 0.03, None),  # 5
    (17.4977, 0.3, (1.661, 20.37)),
    (5.3296, 0.5399, None),
    (-122.207, 0.4193, (1.535, 55.69)),
    (-16.3541, 0.5351, None),
    (-9.0682, 0.4049, (1.661, 20.37)),  # 10
    (20.4917, 0.1892, None),
    (3.0681, 1.0549, (1.614, 25.59)),
    (8.6239, 0.7171, None),
    (4.7963, 0.8275, (1.535, 55.69)),
    (2.2757, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.8586, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.239301, 5.001384e-03, -5.735291e-03, 6.076302e-03, -8.085853e-03, 5.867824e-03, -2.69969e-03, 7.590323e-04, -1.16097e-04, 7.339351e-06),
    2: (-44.13349, 2.619054e-02, -4.685425e-02, 4.012432e-02, -3.277799e-02, 2.089369e-02, -8.792721e-03, 2.273962e-03, -3.276961e-04, 2.01019e-05),
    4: (-82.85783, 6.658274e-02, -9.86226e-02, 1.043293e-01, -8.518533e-02, 5.119217e-02, -2.033668e-02, 4.97343e-03, -6.761359e-04, 3.878471e-05),
    5: (0.0, 1.619229e-02, -4.19839e-02, 4.945194e-02, -4.658936e-02, 3.552481e-02, -1.897892e-02, 6.269114e-03, -1.130888e-03, 8.468839e-05),
    6: (0.0, 1.025591e-02, -3.78647e-02, 5.356294e-02, -5.440669e-02, 4.181126e-02, -2.240571e-02, 7.589686e-03, -1.429466e-03, 1.132318e-04),
    7: (-2.139953, -7.220425e-04, 5.403466e-04, 7.652225e-04, 1.724689e-03, -2.051399e-03, 9.780406e-04, -1.590413e-04, -6.785843e-06, 3.235464e-06),
    8: (0.0, -1.622422e-02, -6.810502e-03, 1.105591e-02, -2.072664e-02, 2.167889e-02, -1.327505e-02, 4.813962e-03, -9.368723e-04, 7.445499e-05),
    9: (0.0, -1.374153e-02, 4.908028e-04, -3.536142e-03, -7.387937e-04, 2.849025e-03, -1.926448e-03, 6.813713e-04, -1.216418e-04, 8.354994e-06),
    10: (7.306567, -1.707288e-02, 1.863097e-02, -1.06458e-02, 3.006603e-03, -7.749457e-04, 2.927627e-04, -7.605686e-05, 9.659436e-06, -4.728054e-07),
    11: (0.0, -8.615693e-02, 5.291339e-02, -2.63287e-02, 9.609119e-03, -2.673211e-03, 5.529481e-04, -7.525085e-05, 5.742285e-06, -1.82909e-07),
    12: (-3.965167, -5.066554e-02, 2.532976e-02, -1.299126e-02, 4.514278e-03, -1.109119e-03, 1.894617e-04, -2.124096e-05, 1.386362e-06, -3.924191e-08),
    13: (3.711253, 5.441687e-03, -4.500987e-03, 4.129237e-04, 5.470898e-05, -2.069988e-05, 2.771694e-06, -2.019998e-07, 7.929836e-09, -1.312193e-10),
    14: (-5.129381, -7.037105e-02, 2.059645e-02, -4.863987e-03, 7.742147e-04, -7.770568e-05, 4.890061e-06, -1.880855e-07, 4.053273e-09, -3.757735e-11),
    15: (-5.972971, -3.285238e-02, 7.730932e-03, -1.384907e-03, 1.560089e-04, -1.121279e-05, 5.261582e-07, -1.581154e-08, 2.774942e-10, -2.158794e-12),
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
