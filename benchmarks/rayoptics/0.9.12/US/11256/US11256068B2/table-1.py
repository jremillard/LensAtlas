"""US11256068B2/table-1: miniature camera lens, 7 elements, 5.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.44 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.31, 0.912, (1.544, 56.1)),  # 1: stop
    (10.53, 0.164, None),
    (6.94, 0.234, (1.671, 19.3)),
    (3.85, 0.422, None),
    (29.14, 0.398, (1.544, 56.1)),  # 5
    (-24.16, 0.264, None),
    (-15.48, 0.384, (1.661, 20.4)),
    (60.01, 0.421, None),
    (6.03, 0.391, (1.568, 37.4)),
    (5.66, 0.341, None),  # 10
    (3.16, 0.721, (1.544, 56.1)),
    (-6.06, 0.608, None),
    (-4.75, 0.4, (1.544, 56.1)),
    (2.67, 0.305, None),
    (0.0, 0.21, (1.514, 64.1)),  # 15
    (0.0, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.0366, 1.16e-02, -8e-04, 4.8e-03, -6.2e-03, 4.7e-03, -2e-03, 5e-04, -4.53e-05),
    2: (23.6958, -2.34e-02, 2.12e-02, -1.93e-02, 1.53e-02, -9.6e-03, 3.8e-03, -8e-04, 1e-04),
    3: (14.9297, -6.3e-02, 5.7e-02, -3.46e-02, 1.48e-02, -3.4e-03, -2e-04, 4e-04, -1e-04),
    4: (0.1548, -4.9e-02, 6.78e-02, -8.16e-02, 1.019e-01, -9.34e-02, 5.51e-02, -1.83e-02, 2.7e-03),
    5: (0.0, -4.23e-02, 5.89e-02, -1.884e-01, 3.228e-01, -3.302e-01, 1.974e-01, -6.37e-02, 8.6e-03),
    6: (1.2398, -4.05e-02, 1.31e-02, -3.36e-02, 3.82e-02, -2.92e-02, 1.34e-02, -3.1e-03, 3e-04),
    7: (0.0, -7.91e-02, 8.2e-02, -1.699e-01, 2.105e-01, -1.653e-01, 7.85e-02, -2.06e-02, 2.3e-03),
    8: (0.0, -7.33e-02, 6.32e-02, -8.6e-02, 7.73e-02, -4.52e-02, 1.63e-02, -3.3e-03, 3e-04),
    9: (0.0, -1.024e-01, 7.94e-02, -5.51e-02, 2.59e-02, -8.2e-03, 1.7e-03, -2e-04, 1.1e-05),
    10: (-64.3279, -1.135e-01, 6.39e-02, -3.7e-02, 1.6e-02, -4.5e-03, 8e-04, -1e-04, 3.26e-06),
    11: (-6.4594, -2.09e-02, 6.2e-03, -3.6e-03, 1e-04, 2e-04, -4.09e-05, 3.12e-06, -8.7e-08),
    12: (-96.2611, 1.52e-02, 6.8e-03, -7.3e-03, 2.1e-03, -3e-04, 2.36e-05, -9.62e-07, 1.55e-08),
    13: (-8.2127, -8.27e-02, 3.27e-02, -5.9e-03, 6e-04, -3.9e-05, 1.43e-06, -2.71e-08, 1.86e-10),
    14: (-13.2198, -4.55e-02, 1.59e-02, -3.6e-03, 5e-04, -4.84e-05, 2.91e-06, -1.07e-07, 2.19e-09),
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
# From surface 14, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
