"""US9535235B2/example-5: miniature camera lens, 5 elements, 3.04 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.04 / 2
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.221, None),  # 1: stop
    (1.295, 0.478, (1.544, 55.57)),
    (-90.0, 0.042, None),
    (5.23, 0.185, (1.635, 23.97)),
    (1.78, 0.324, None),  # 5
    (0.0, 0.434, (1.535, 56.16)),
    (0.0, 0.257, None),
    (-3.94, 0.401, (1.544, 55.57)),
    (-0.746, 0.015, None),
    (2.581, 0.271, (1.535, 56.16)),  # 10
    (0.812, 0.323, None),
    (-2.1793, 0.202, (1.535, 56.16)),
    (-90.0, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.491, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.4, -9.533e-02, 7.999e-02, -9.243e-01, 1.047e+00, 1.092e+00, -3.108e+00),
    3: (0.0, -3.619e-01, 2.175e+00, -7.599e+00, 1.77e+01, -2.515e+01, 1.452e+01),
    4: (0.0, -6.459e-01, 3.721e+00, -1.167e+01, 2.44e+01, -3.311e+01, 1.974e+01),
    5: (-10.3, -1.236e-01, 1.676e+00, -3.984e+00, 6.095e+00, -7.168e+00, 4.51e+00),
    6: (0.0, -2.495e-01, 2.804e-01, -3.658e-01, 9.93e-01, -7.65e-01, 0.0),
    7: (0.0, -2.601e-01, 1.442e-01, -2.674e-01, 2.402e-01, 0.0, 0.0),
    8: (0.0, 4.933e-02, -1.711e-01, 2.357e-03, 8.243e-02, -5.936e-02, 0.0),
    9: (-5.504, -2.025e-01, 2.405e-01, -1.74e-01, 1.34e-01, -5.416e-02, 3.884e-03),
    10: (0.0, -4.168e-01, 1.262e-01, 1.634e-02, -1.045e-02, 2.257e-03, -9.585e-04),
    11: (-8.862, -2.11e-01, 1.105e-01, -4.262e-02, 1.179e-02, -2.696e-03, 3.113e-04),
    12: (0.0, 9.999e-02, -1.622e-02, -1.281e-04, 4.22e-04, 0.0, 0.0),
    13: (0.0, -3.193e-02, 2.491e-03, 1.423e-03, -3.129e-04, 0.0, 0.0),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
