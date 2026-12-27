"""US9261675B2/example-5: miniature camera lens, 5 elements, 3.785 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.785 / 2.24
HALF_FIELD = 37.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.575, 0.503, (1.544, 55.57)),
    (-7.04, 0.052, None),
    (-5.791, 0.254, (1.639, 23.25)),
    (4.8, 0.326, None),  # 5
    (3.916, 0.25, (1.639, 23.25)),
    (3.735, 0.467, None),
    (-2.103, 0.525, (1.535, 55.66)),
    (-0.78, 0.244, None),
    (-6.895, 0.377, (1.535, 55.66)),  # 10
    (1.249, 0.3, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.938, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1114, -4.362e-02, 6.795e-02, -3.181e-01, 4.234e-01, -3.53e-01, 5.217e-02),
    3: (0.0, -8.721e-02, 5.643e-01, -1.894e+00, 3.56e+00, -3.839e+00, 1.659e+00),
    4: (0.0, -7.797e-02, 9.163e-01, -2.731e+00, 5.022e+00, -5.225e+00, 2.233e+00),
    5: (-11.83, -1.207e-01, 5.684e-01, -1.53e+00, 2.517e+00, -2.548e+00, 1.019e+00),
    6: (0.0, -3.712e-01, 1.355e-01, -7.078e-01, 1.377e+00, -1.258e+00, 4.887e-01),
    7: (0.0, -2.566e-01, 5.763e-02, -1.211e-01, 1.276e-01, 1.418e-02, 1.85e-02),
    8: (0.0, -6.304e-02, 2.009e-01, -1.089e-01, -1.454e-01, 2.112e-01, -7.833e-02),
    9: (-2.718, -1.155e-01, 9.473e-02, 8.519e-03, 1.595e-02, -2.713e-02, 6.455e-03),
    10: (0.0, -1.596e-02, -1.659e-02, 1.091e-02, -2.894e-03, 3.632e-04, -1.432e-05),
    11: (-10.6, -8.879e-02, 3.504e-02, -1.211e-02, 2.34e-03, -2.281e-04, 5.06e-06),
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
