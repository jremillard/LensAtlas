"""US10203482B2/example-6: miniature camera lens, 6 elements, 3.83 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 3.83 / 2.15
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.265, None),  # 1: stop
    (1.444, 0.58, (1.5443, 55.86)),
    (4.908, 0.028, None),
    (5.747, 0.223, (1.6391, 23.25)),
    (2.904, 0.253, None),  # 5
    (4.224, 0.36, (1.5348, 55.66)),
    (5.604, 0.283, None),
    (6.573, 0.32, (1.6391, 23.25)),
    (4.232, 0.248, None),
    (12.36, 0.534, (1.5348, 55.66)),  # 10
    (-1.34, 0.102, None),
    (-15.883, 0.508, (1.5348, 55.66)),
    (1.116, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.552, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.03, 3.317e-02, 4.506e-02, -1.365e-01, 1.982e-01, -1.452e-01, 0.0, 0.0),
    3: (0.0, -3.693e-01, 8.164e-01, -9.819e-01, 3.965e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.006e-01, 1.113e+00, -1.381e+00, 7.323e-01, -6.486e-02, 0.0, 0.0),
    5: (-25.0, 1.238e-02, 3.578e-01, -4.76e-01, 3.644e-01, -3.459e-02, 0.0, 0.0),
    6: (0.0, -1.199e-01, -7.253e-02, 4.698e-01, -1.07e+00, 1.054e+00, -3.225e-01, 0.0),
    7: (0.0, -1.295e-01, 1.416e-01, -4.336e-01, 6.745e-01, -6.075e-01, 2.478e-01, 0.0),
    8: (0.0, -1.908e-01, 1.087e-01, 2.771e-02, -2.129e-01, 1.886e-01, -6.522e-02, 0.0),
    9: (0.0, -2.13e-01, 1.111e-01, -2.788e-02, -3.66e-02, 5.533e-02, -2.829e-02, 4.795e-03),
    10: (0.0, 8.072e-02, -9.364e-02, 8.791e-03, 1.013e-03, 0.0, 0.0, 0.0),
    11: (-9.688, 9.241e-02, 7.874e-02, -1.948e-01, 1.345e-01, -4.859e-02, 9.371e-03, -7.531e-04),
    12: (0.0, -8.973e-02, -2.778e-02, 4.702e-02, -1.663e-02, 2.509e-03, -1.417e-04, -2.68e-07),
    13: (-8.347, -8.92e-02, 2.903e-02, -7.062e-03, 1.007e-03, -7.062e-05, 1.763e-06, 0.0),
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
