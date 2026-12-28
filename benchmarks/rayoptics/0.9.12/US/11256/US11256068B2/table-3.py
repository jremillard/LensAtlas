"""US11256068B2/table-3: miniature camera lens, 7 elements, 5.44 mm. RayOptics 0.9.12.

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
    (2.31, 0.902, (1.544, 56.1)),  # 1: stop
    (10.41, 0.165, None),
    (6.9, 0.23, (1.671, 19.3)),
    (3.85, 0.425, None),
    (29.98, 0.4, (1.544, 56.1)),  # 5
    (-22.77, 0.254, None),
    (-14.79, 0.381, (1.661, 20.4)),
    (76.35, 0.433, None),
    (5.97, 0.385, (1.568, 37.4)),
    (5.62, 0.35, None),  # 10
    (3.16, 0.724, (1.544, 56.1)),
    (-6.24, 0.611, None),
    (-4.77, 0.404, (1.544, 56.1)),
    (2.67, 0.305, None),
    (0.0, 0.21, (1.514, 64.1)),  # 15
    (0.0, 0.521, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0458, 1.1e-02, 1.6e-03, 1e-04, -1e-03, 1.3e-03, -8e-04, 2e-04, -2.34e-05, -1.89e-11),
    2: (23.3325, -2.37e-02, 2.2e-02, -2.1e-02, 1.69e-02, -1.02e-02, 3.9e-03, -8e-04, 1e-04, -1.89e-11),
    3: (14.9068, -6.26e-02, 5.5e-02, -3.21e-02, 1.39e-02, -3.9e-03, 5e-04, 1e-04, -4.75e-05, -1.89e-11),
    4: (0.1571, -4.9e-02, 6.81e-02, -8.49e-02, 1.1e-01, -1.027e-01, 6.08e-02, -2.01e-02, 2.9e-03, -1.89e-11),
    5: (0.0, -4.35e-02, 6.88e-02, -2.161e-01, 3.638e-01, -3.653e-01, 2.149e-01, -6.83e-02, 9.1e-03, -1.89e-11),
    6: (13.4162, -3.7e-02, 2.4e-03, -1.47e-02, 1.43e-02, -9.3e-03, 3.4e-03, -4e-04, -4.3e-05, -1.89e-11),
    7: (0.0, -7.31e-02, 5.87e-02, -1.264e-01, 1.595e-01, -1.292e-01, 6.37e-02, -1.74e-02, 2e-03, -1.89e-11),
    8: (0.0, -7.25e-02, 6.21e-02, -8.71e-02, 7.98e-02, -4.73e-02, 1.73e-02, -3.5e-03, 3e-04, -1.89e-11),
    9: (0.0, -1.048e-01, 8.41e-02, -6e-02, 2.9e-02, -9.6e-03, 2.1e-03, -3e-04, 1.49e-05, -1.89e-11),
    10: (-63.2478, -1.133e-01, 6.33e-02, -3.49e-02, 1.41e-02, -3.8e-03, 6e-04, -1e-04, 2.56e-06, -1.89e-11),
    11: (-6.5212, -2.05e-02, 6e-03, -3.5e-03, 1e-04, 2e-04, -3.94e-05, 2.98e-06, -8.24e-08, -1.89e-11),
    12: (-98.4791, 1.59e-02, 5.5e-03, -6.5e-03, 1.9e-03, -3e-04, 2e-05, -7.81e-07, 1.18e-08, -1.89e-11),
    13: (-7.8013, -8.14e-02, 3.18e-02, -5.7e-03, 6e-04, -3.69e-05, 1.34e-06, -2.46e-08, 1.48e-10, -1.89e-11),
    14: (-13.1752, -4.5e-02, 1.57e-02, -3.6e-03, 5e-04, -1e-04, 3.37e-06, -1.37e-07, 3.16e-09, -3.2e-11),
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
