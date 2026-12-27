"""US9341823B2/example-8: miniature camera lens, 5 elements, 2.949 mm, f/2.43. RayOptics 0.9.12.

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
EPD = 2.949 / 2.43
HALF_FIELD = 37.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (1.018, 0.438, (1.544, 55.57)),
    (5.93, 0.031, None),
    (95.0, 0.21, (1.635, 23.97)),
    (4.866, 0.318, None),  # 5
    (-5.968, 0.25, (1.614, 25.58)),
    (-8.677, 0.246, None),
    (-3.085, 0.278, (1.614, 25.58)),
    (-6.702, 0.095, None),
    (1.24, 0.585, (1.535, 55.66)),  # 10
    (1.102, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.969e-02, 2.309e-01, -1.87e+00, 4.287e+00, -4.18e+00, -4.355e+00, 0.0),
    3: (0.0, -7.269e-02, -2.043e+00, 1.197e+01, -4.139e+01, 6.007e+01, -2.533e+01, 0.0),
    4: (0.0, 9.271e-02, -1.213e+00, 1.095e+01, -4.177e+01, 6.389e+01, -2.31e+01, 0.0),
    5: (56.27, 1.289e-01, 8.378e-01, -2.463e+00, 1.023e+01, -3.111e+01, 3.811e+01, 0.0),
    6: (0.0, -1.513e-01, -7.55e-02, -1.04e+01, 7.846e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.557e-01, -2.342e+00, 3.369e+00, 5.58e+00, -2.491e+01, 3.181e+01, -1.42e+01),
    8: (0.3318, 1.474e+00, -5.303e+00, 1.066e+01, -1.642e+01, 1.74e+01, -1.098e+01, 2.962e+00),
    9: (16.73, 7.663e-01, -2.023e+00, 2.397e+00, -1.747e+00, 7.842e-01, -1.833e-01, 1.274e-02),
    10: (-2.337, -6.643e-01, 4.459e-01, -1.871e-01, 9.453e-02, -4.483e-02, 1.17e-02, -1.185e-03),
    11: (-4.193, -3.499e-01, 2.763e-01, -1.983e-01, 1.107e-01, -4.099e-02, 8.271e-03, -6.698e-04),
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
