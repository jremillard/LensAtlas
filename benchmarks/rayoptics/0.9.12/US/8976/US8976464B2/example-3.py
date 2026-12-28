"""US8976464B2/example-3: miniature camera lens, 4 elements, 2.22 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.22 / 2.2
HALF_FIELD = 33.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.057, None),  # 1: stop
    (1.459, 0.471, (1.5346, 56.16)),
    (-1.849, 0.057, None),
    (-7.075, 0.245, (1.6355, 23.91)),
    (2.247, 0.272, None),  # 5
    (-1.218, 0.547, (1.5346, 56.16)),
    (-0.55, 0.027, None),
    (2.105, 0.374, (1.5346, 56.16)),
    (0.6, 0.25, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 10
    (0.0, 0.557, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.682e-02, -3.605e-02, -2.638e+00, 8.511e+00, -2.045e+01, 0.0, 0.0),
    3: (0.0, 6.039e-01, -5.741e+00, 1.34e+01, -1.344e+01, 0.0, 0.0, 0.0),
    4: (0.0, 7.73e-01, -7.379e+00, 1.496e+01, -7.892e+00, -4.153e-01, 0.0, 0.0),
    5: (0.0, 5.671e-01, -3.803e+00, 8.367e+00, -1.203e+01, 8.802e+00, 0.0, 0.0),
    6: (0.0, 7.032e-01, -8.101e-01, 4.171e+00, -1.146e+01, 9.421e+00, 0.0, 0.0),
    7: (-3.614, -4.822e-01, 1.24e+00, -1.314e+00, 2.831e+00, -2.137e+00, 0.0, 0.0),
    8: (0.0, -5.708e-01, 6.124e-01, -4.352e-01, 1.394e-01, 4.478e-02, -2.988e-02, 0.0),
    9: (-6.128, -4.01e-01, 5.405e-01, -6.86e-01, 5.965e-01, -3.325e-01, 1.019e-01, -1.235e-02),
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
