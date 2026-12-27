"""US10191253B2/example-8: camera lens, 12 elements, 14.43 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 14.43 / 1.29
HALF_FIELD = 41.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.177, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (21.613, 1.5, (1.497, 81.55)),
    (16.408, 3.71, None),
    (33.13, 4.48, (1.96883, 28)),  # 5
    (-186.862, 1.04, (1.54957, 51.13)),
    (14.44, 9.33, None),
    (-18.541, 1.2, (1.85478, 24.8)),
    (28.572, 5.84, (1.72861, 54.71)),
    (-30.117, 1.54, None),  # 10
    (286.405, 4.55, (1.99807, 29.24)),
    (-33.276, 0.43, None),
    (36.446, 3.78, (1.72662, 54.82)),
    (-2481.168, 1.4, None),
    (0.0, 4.1, None),  # 15: stop
    (84.278, 1.2, (1.88202, 37.22)),
    (24.173, 8.69, None),
    (42.431, 4.89, (1.72905, 54.69)),
    (-31.908, 2.1, None),
    (-82.933, 1.5, (1.84665, 23.78)),  # 20
    (36.531, 5.54, (1.60104, 64.35)),
    (-28.145, 13.06, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.19654e-05, -2.8163e-07, 7.08313e-13),
    4: (0.0, 5.38337e-05, -3.12605e-07, -7.1751e-10),
    16: (0.0, -1.30471e-05, 1.96636e-07, -5.69299e-10),
    17: (0.0, -7.78499e-06, 1.8651e-07, -3.57991e-10),
    18: (0.0, -1.3405e-07, 8.63654e-09, -4.17685e-11),
    19: (0.0, 2.46242e-05, -1.08174e-08, -3.39479e-11),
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
