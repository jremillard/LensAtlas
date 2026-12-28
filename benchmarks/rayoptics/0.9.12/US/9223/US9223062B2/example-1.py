"""US9223062B2/example-1: miniature camera lens, 4 elements, 2.89 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 2.89 / 2.24
HALF_FIELD = 37.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.344, 0.527, (1.5346, 56.16)),
    (-3.346, 0.034, None),
    (-4.924, 0.3, (1.6142, 25.58)),
    (3.059, 0.56, None),  # 5
    (-3.821, 0.613, (1.5346, 56.16)),
    (-0.763, 0.036, None),
    (4.343, 0.4, (1.5346, 56.16)),
    (0.662, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2548, -2.698e-02, 1.23e-01, -9.851e-01, 2.014e+00, -1.795e+00, 0.0, 0.0),
    3: (0.0, 4.854e-01, -2.371e+00, 6.115e+00, -8.047e+00, 3.937e+00, 0.0, 0.0),
    4: (0.0, 5.673e-01, -2.206e+00, 5.654e+00, -6.81e+00, 3.226e+00, 0.0, 0.0),
    5: (-0.05764, 2.529e-01, -3.346e-01, 3.421e-01, 5.099e-01, -5.118e-01, 0.0, 0.0),
    6: (-6.591, 1.852e-01, -4.928e-01, 1.15e+00, -1.997e+00, 1.814e+00, -6.96e-01, -6.412e-04),
    7: (-4.975, -4.839e-02, 1.048e-03, 6.438e-02, 4.744e-03, -7.52e-02, 5.174e-02, -1.145e-02),
    8: (0.0, -3.259e-01, 1.192e-01, 9.796e-03, -6.506e-03, -3.045e-03, 1.42e-03, -1.477e-04),
    9: (-5.729, -1.906e-01, 1.192e-01, -6.064e-02, 1.92e-02, -3.355e-03, 1.696e-04, 1.817e-05),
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
