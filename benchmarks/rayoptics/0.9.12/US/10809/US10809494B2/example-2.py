"""US10809494B2/example-2: miniature camera lens, 5 elements, 5.4 mm, f/2.09. RayOptics 0.9.12.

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
EPD = 5.4 / 2.09
HALF_FIELD = 22.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.75, None),  # 1: stop
    (1.4429, 1.0227, (1.544, 55.86)),
    (-70.9771, 0.2606, None),
    (-4.4484, 0.2329, (1.661, 20.37)),
    (5.0441, 0.2447, None),  # 5
    (13.4574, 0.3876, (1.661, 20.37)),
    (54.8964, 0.8788, None),
    (-3.2251, 0.2941, (1.544, 55.86)),
    (-15.0431, 0.0727, None),
    (-55.7918, 0.9964, (1.661, 20.37)),  # 10
    (-50.0, 0.1, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.5604, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.212629e-03, 1.399415e-03, 3.036777e-04, -9.964776e-04, 3.116416e-04, 0.0, 0.0),
    3: (0.0, 6.519639e-02, -1.922983e-02, -1.23431e-02, 1.503697e-02, -3.859927e-03, 0.0, 0.0),
    4: (0.0, 2.437222e-01, -3.129261e-01, 3.341045e-01, -2.904179e-01, 2.83657e-01, -1.924156e-01, 5.617813e-02),
    5: (0.0, 1.968097e-01, -8.486969e-01, 4.7479e+00, -1.773828e+01, 3.832227e+01, -4.298765e+01, 1.97982e+01),
    6: (0.0, -1.262989e-01, -5.100122e-01, 3.36274e+00, -1.197436e+01, 2.379143e+01, -2.445516e+01, 1.03541e+01),
    7: (0.0, -6.531912e-02, -1.021886e-02, 4.883367e-01, -1.78147e+00, 3.49261e+00, -3.15e+00, 1.189007e+00),
    8: (0.0, 2.073036e-03, -1.614293e-01, 1.810588e-01, -9.21383e-02, 2.349837e-02, -2.637752e-03, 2.764803e-04),
    9: (0.0, 9.767431e-02, -2.019847e-01, 1.22248e-01, -3.774958e-02, 5.862099e-03, -6.619518e-04, 4.743618e-05),
    10: (0.0, 2.676764e-02, -3.597268e-02, -2.167341e-02, 3.024803e-02, -1.238345e-02, 2.137989e-03, -1.326379e-04),
    11: (0.0, -5.106757e-02, 1.613648e-02, -3.388748e-03, -2.054324e-03, 1.286919e-03, -2.617532e-04, 1.855499e-05),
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
