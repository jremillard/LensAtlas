"""US9389395B2/example-3: miniature camera lens, 4 elements, 2.83 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 2.83 / 2.3
HALF_FIELD = 38.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.189, 0.545, (1.5438, 55.57)),
    (-5.427, 0.045, None),
    (-3.359, 0.19, (1.6349, 23.97)),
    (7.147, 0.461, None),  # 5
    (-2.15, 0.729, (1.5348, 55.66)),
    (-0.594, 0.103, None),
    (-3.166, 0.367, (1.5348, 55.66)),
    (0.821, 0.23, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.593, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.709e-02, 1.364e-01, -1.355e+00, 3.465e+00, -4.725e+00, 0.0, 0.0),
    3: (0.0, 2.212e-01, -1.065e+00, -2.899e+00, 1.207e+01, -1.177e+01, 0.0, 0.0),
    4: (0.0, 7.28e-01, -2.127e+00, -1.063e+00, 1.167e+01, -1.158e+01, 0.0, 0.0),
    5: (8.324, 6.501e-01, -1.209e+00, 8.995e-01, 5.665e+00, -2.133e+01, 3.785e+01, -2.623e+01),
    6: (0.0, -1.157e-01, 7.07e-01, -3.132e+00, 5.7e+00, -4.79e+00, 1.101e+00, 0.0),
    7: (-3.35, -1.695e-01, 1.906e-01, -6.101e-01, 1.029e+00, -9.67e-01, 6.191e-01, -1.858e-01),
    8: (2.619, 2.269e-01, -7.384e-01, 9.025e-01, -5.718e-01, 2.135e-01, -4.507e-02, 4.182e-03),
    9: (-8.339, -1.375e-01, 7.422e-02, -5.232e-02, 3.037e-02, -1.141e-02, 2.29e-03, -1.824e-04),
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
