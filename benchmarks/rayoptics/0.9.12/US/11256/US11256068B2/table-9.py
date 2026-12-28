"""US11256068B2/table-9: miniature camera lens, 7 elements, 6.79 mm. RayOptics 0.9.12.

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
EPD = 6.79 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.7185076, 1.092, (1.544, 56.1)),  # 1: stop
    (12.76, 0.175, None),
    (8.66, 0.23, (1.671, 19.3)),
    (4.58, 0.542, None),
    (58.3, 0.437, (1.544, 56.1)),  # 5
    (-37.343513, 0.233, None),
    (-39.38, 0.455, (1.639, 23.5)),
    (197.62, 0.629, None),
    (6.51, 0.37, (1.568, 37.4)),
    (4.86, 0.417, None),  # 10
    (2.5, 0.544, (1.544, 56.1)),
    (7.54, 1.368, None),
    (-4.08, 0.42, (1.544, 56.1)),
    (7.41, 0.377, None),
    (0.0, 0.21, (1.514, 64.2)),  # 15
    (0.0, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0355, 8e-04, 1.47e-02, -1.93e-02, 1.61e-02, -8.5e-03, 2.9e-03, -6e-04, 1e-04, -3.66e-06),
    2: (23.243, -1.91e-02, 1e-02, 9e-04, -6.2e-03, 5.1e-03, -2.3e-03, 6e-04, -1e-04, 4.77e-06),
    3: (16.0208, -5.71e-02, 4.46e-02, -1.41e-02, -6.5e-03, 1.06e-02, -6e-03, 1.8e-03, -3e-04, 2.02e-05),
    4: (0.9155, -4.38e-02, 3.85e-02, -1.32e-02, -2e-03, 4.9e-03, -2.3e-03, 5e-04, -1.72e-05, -4.19e-06),
    5: (0.0, -2.12e-02, -1.59e-02, 3.93e-02, -5.2e-02, 4.26e-02, -2.17e-02, 6.7e-03, -1.1e-03, 1e-04),
    6: (-43.9004, -4.42e-02, 3.84e-02, -6.99e-02, 8.11e-02, -5.81e-02, 2.63e-02, -7.4e-03, 1.2e-03, -1e-04),
    7: (0.0, -4.12e-02, 3.4e-03, 3.5e-03, -1.34e-02, 1.7e-02, -1.1e-02, 3.9e-03, -7e-04, 1e-04),
    8: (0.0, -3.71e-02, 1.71e-02, -1.7e-02, 9.8e-03, -2.8e-03, 1e-04, 2e-04, -4.53e-05, 3.78e-06),
    9: (0.0, -7.61e-02, 5.58e-02, -3.44e-02, 1.47e-02, -4.5e-03, 9e-04, -1e-04, 9.8e-06, -3.3e-07),
    10: (-75.9915, -6.68e-02, 2.92e-02, -1.01e-02, 2.3e-03, -4e-04, 1e-04, -4.85e-06, 2.85e-07, -7.22e-09),
    11: (-8.2269, 1.31e-02, -1.36e-02, 3.6e-03, -8e-04, 1e-04, -1.04e-05, 5.57e-07, -1.59e-08, 1.9e-10),
    12: (-38.3867, 3.73e-02, -2.06e-02, 5.1e-03, -8e-04, 1e-04, -7.88e-06, 3.83e-07, -1.03e-08, 1.18e-10),
    13: (-3.1329, -3.41e-02, 6.3e-03, -4e-04, -7.92e-07, 1.14e-06, -4.71e-08, 1.78e-10, 2.87e-11, -5.13e-13),
    14: (-42.1372, -2.48e-02, 4.1e-03, -4e-04, 2.77e-05, -1.22e-06, 3.46e-08, -6.33e-10, 9.25e-12, -1.06e-13),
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
