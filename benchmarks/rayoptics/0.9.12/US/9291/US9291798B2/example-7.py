"""US9291798B2/example-7: miniature camera lens, 6 elements, 3.344 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.344 / 2.2
HALF_FIELD = 40.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.115, None),  # 1: stop
    (2.121, 0.537, (1.5438, 55.57)),
    (-5.395, 0.024, None),
    (6.363, 0.3, (1.6349, 23.97)),
    (1.929, 0.297, None),  # 5
    (10.412, 0.438, (1.5346, 56.16)),
    (-9.392, 0.267, None),
    (-1.661, 0.696, (1.5346, 56.16)),
    (-0.895, 0.025, None),
    (7.621, 0.36, (1.6349, 23.97)),  # 10
    (3.371, 0.071, None),
    (2.819, 0.532, (1.5346, 56.16)),
    (1.076, 0.4, None),
    (0.0, 0.21, (1.564, 51.3)),
    (0.0, 0.566, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.267e-02, -1.747e-02, 9.84e-03, -7.903e-02, 0.0, 0.0, 0.0),
    3: (0.0, 7.401e-02, -1.34e-01, -1.367e-01, 1.031e-01, 0.0, 0.0, 0.0),
    4: (0.0, -2.585e-02, 7.707e-02, -3.873e-01, 2.664e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.496e-01, 2.317e-01, -3.189e-01, 1.591e-01, 0.0, 0.0, 0.0),
    6: (0.0, -1.198e-01, 8.765e-03, -7.044e-02, 1.044e-01, 0.0, 0.0, 0.0),
    7: (0.0, -4.751e-02, -9.571e-03, -2.603e-02, 4.047e-02, 0.0, 0.0, 0.0),
    8: (0.0, 7.918e-02, 6.63e-02, -1.091e-02, -3.372e-03, 0.0, 0.0, 0.0),
    9: (-2.828, -1.022e-01, 7.339e-02, 5.185e-03, -6.402e-03, 2.598e-04, -4.966e-05, 0.0),
    10: (0.0, -1.973e-02, -1.431e-02, 3.596e-03, -2.139e-03, 4.259e-04, 0.0, 0.0),
    11: (0.0, -4.227e-02, -2.868e-03, 7.17e-04, -3.99e-05, 4.923e-05, -7.958e-06, 0.0),
    12: (0.0, -1.066e-01, 1.736e-02, 7.206e-04, -5.154e-04, 3.437e-05, 2.717e-06, -3.005e-07),
    13: (-5.803, -5.608e-02, 1.313e-02, -2.402e-03, 2.697e-04, -1.935e-05, 9.1e-07, 0.0),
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
