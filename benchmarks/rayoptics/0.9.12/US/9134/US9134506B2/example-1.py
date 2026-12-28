"""US9134506B2/example-1: miniature camera lens, 5 elements, 3.27 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 3.27 / 2.6
HALF_FIELD = 42.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.238, 0.44, (1.544, 55.6)),
    (-7.636, 0.03, None),
    (-6.63, 0.25, (1.638, 23.3)),
    (3.665, 0.21, None),  # 5
    (6.102, 0.333, (1.535, 56.1)),
    (5.346, 0.267, None),
    (-1.607, 0.347, (1.544, 55.6)),
    (-0.772, 0.421, None),
    (-3.843, 0.25, (1.525, 56)),  # 10
    (1.246, 0.2, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.18, 1.485e-03, -1.757e-01, -2.386e-01, -3.473e-01, 0.0, 0.0, 0.0),
    3: (0.0, -4.595e-02, -4.501e-02, -5.98e-02, -1.528e+00, 2.039e+00, 0.0, 0.0),
    4: (0.0, 2.775e-01, 4.381e-01, -2.765e-01, -1.364e+00, 2.539e+00, 0.0, 0.0),
    5: (0.0, 2.719e-01, 3.789e-01, -2.34e-01, 6.182e-01, 1.806e+00, -4.048e+00, 0.0),
    6: (0.0, -3.949e-01, 1.686e-01, 1.194e-01, -4.405e-01, 1.206e-01, 1.01e+00, 1.062e+00),
    7: (7.681, -1.857e-01, -1.747e-01, 2.614e-02, -1.002e-01, 8.639e-02, 8.939e-02, -6.472e-02),
    8: (-18.25, 1.212e-01, -1.689e-01, -1.225e-01, 9.822e-03, -4.558e-02, 2.101e-02, 0.0),
    9: (-3.759, 9.767e-03, 1.593e-01, -1.787e-01, 8.441e-02, -1.275e-02, -1.146e-03, 0.0),
    10: (0.0, -2.135e-01, 7.426e-02, 5.393e-04, 1.646e-04, -3.436e-04, -1.043e-04, 0.0),
    11: (-15.15, -1.918e-01, 9.146e-02, -2.977e-02, 4.657e-03, -3.577e-04, 2.641e-05, -1.253e-05),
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
