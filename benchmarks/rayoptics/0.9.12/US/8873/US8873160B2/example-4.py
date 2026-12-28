"""US8873160B2/example-4: telephoto lens, 13 elements, 53.78 mm, f/2.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 53.78 / 2.98
HALF_FIELD = 11.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-246.883, 4.5, (1.64481, 58.09)),  # 1
    (-37.38, 0.1, None),
    (91.646, 3.59, (1.61028, 36.6)),
    (-88.866, 1.3, None),
    (-33.24, 1.6, (1.88229, 40.23)),  # 5
    (-147.073, 0.1, None),
    (35.024, 4.06, (1.48802, 70.2)),
    (-66.541, 3.88, None),
    (-36.257, 1.2, (1.74337, 52.85)),
    (22.083, 3.02, None),  # 10
    (-23.196, 1.2, (1.64503, 33.33)),
    (24.38, 3.07, (1.86047, 37.55)),
    (-24.723, 8.12, None),
    (0.0, 6.07, None),  # 14: stop
    (79.949, 2.96, (1.54697, 64.26)),  # 15
    (-68.497, 0.1, None),
    (45.502, 4.0, (1.69132, 56.07)),
    (-18.417, 1.2, (1.85542, 26.55)),
    (-48.342, 0.1, None),
    (45.054, 1.2, (1.60101, 60.46)),  # 20
    (14.197, 26.85, None),
    (-36.412, 1.2, (1.50083, 62.79)),
    (40.0, 4.5, (1.883, 40.77)),
    (-37.873, 14.92, None),
]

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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
