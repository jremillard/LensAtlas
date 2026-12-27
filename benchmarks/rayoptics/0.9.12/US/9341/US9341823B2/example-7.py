"""US9341823B2/example-7: miniature camera lens, 5 elements, 2.839 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 2.839 / 2.41
HALF_FIELD = 38.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (1.008, 0.456, (1.544, 55.57)),
    (42.064, 0.033, None),
    (-6.408, 0.21, (1.639, 23.25)),
    (4.99, 0.295, None),  # 5
    (95.0, 0.23, (1.535, 55.66)),
    (30.114, 0.274, None),
    (-1.895, 0.292, (1.639, 23.25)),
    (-2.595, 0.03, None),
    (1.061, 0.539, (1.535, 55.66)),  # 10
    (0.891, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.806e-02, 2.877e-01, -1.768e+00, 3.86e+00, -4.148e+00, -4.355e+00, 0.0),
    3: (0.0, -2.978e-02, -1.972e+00, 1.209e+01, -4.19e+01, 5.998e+01, -2.499e+01, 0.0),
    4: (-262.2, 8.556e-02, -1.237e+00, 1.113e+01, -4.195e+01, 6.417e+01, -2.377e+01, 0.0),
    5: (56.59, 1.73e-01, 8.373e-01, -2.953e+00, 1.08e+01, -2.938e+01, 3.811e+01, 0.0),
    6: (0.0, -2.12e-01, -2.195e-01, -1.012e+01, 7.791e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.142e-01, -2.396e+00, 3.28e+00, 5.637e+00, -2.494e+01, 3.177e+01, -1.401e+01),
    8: (-20.11, 1.48e+00, -5.356e+00, 1.081e+01, -1.631e+01, 1.661e+01, -1.047e+01, 3.062e+00),
    9: (-6.981, 8.858e-01, -2.096e+00, 2.373e+00, -1.75e+00, 7.937e-01, -1.777e-01, 1.058e-02),
    10: (-4.876, -6.458e-01, 4.483e-01, -1.879e-01, 9.458e-02, -4.484e-02, 1.173e-02, -1.197e-03),
    11: (-5.237, -3.403e-01, 2.73e-01, -1.995e-01, 1.113e-01, -4.106e-02, 8.246e-03, -6.594e-04),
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
