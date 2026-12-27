"""US9291798B2/example-5: miniature camera lens, 6 elements, 6.916 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.916 / 2.4
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.21, None),  # 1: stop
    (4.041, 1.047, (1.5438, 55.57)),
    (-11.886, 0.157, None),
    (12.813, 0.45, (1.6142, 25.58)),
    (3.618, 0.537, None),  # 5
    (11.71, 0.805, (1.5346, 56.16)),
    (-29.145, 0.598, None),
    (-3.161, 1.201, (1.5346, 56.16)),
    (-1.991, 0.045, None),
    (10.872, 0.8, (1.6142, 25.58)),  # 10
    (5.134, 0.552, None),
    (7.25, 1.322, (1.5346, 56.16)),
    (2.811, 0.7, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.853, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.474e-03, -1.289e-03, 1.559e-04, -1.83e-04, 0.0, 0.0, 0.0),
    3: (0.0, 6.458e-03, -4.96e-03, -3.592e-04, 9.662e-05, 0.0, 0.0, 0.0),
    4: (0.0, -5.685e-04, 1.067e-03, -2.297e-03, 4.656e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.33e-02, 5.792e-03, -1.964e-03, 2.553e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.392e-02, 1.054e-03, -3.285e-04, 1.262e-04, 0.0, 0.0, 0.0),
    7: (0.0, -8.317e-03, -1.239e-04, -1.186e-04, 7.792e-05, 0.0, 0.0, 0.0),
    8: (0.0, 1.987e-03, 3.203e-03, 3.133e-06, -1.964e-05, 0.0, 0.0, 0.0),
    9: (-2.512, -1.044e-02, 1.924e-03, 6.566e-05, -1.041e-05, -2.908e-07, -1.083e-08, 0.0),
    10: (0.0, 1.701e-04, -9.337e-04, 5.271e-05, -3.837e-06, 1.69e-07, 0.0, 0.0),
    11: (0.0, -7.304e-03, -6.145e-05, 4.496e-06, -1.38e-07, 2.687e-08, -1.006e-09, 0.0),
    12: (0.0, -1.291e-02, 5.602e-04, 6.196e-06, -9.614e-07, 1.342e-08, 3.714e-10, -8.245e-12),
    13: (-6.302, -7.147e-03, 4.007e-04, -1.83e-05, 5.187e-07, -8.217e-09, 7.249e-11, 0.0),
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
