"""US8873160B2/example-3: telephoto lens, 13 elements, 65.91 mm, f/3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 65.91 / 3.11
HALF_FIELD = 9.475

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-153.12, 4.5, (1.66725, 47.37)),  # 1
    (-38.005, 0.1, None),
    (66.243, 3.59, (1.63406, 57.95)),
    (-103.232, 1.3, None),
    (-39.947, 1.6, (1.87823, 37.39)),  # 5
    (-265.288, 0.1, None),
    (25.464, 4.06, (1.488, 70.2)),
    (-203.232, 2.81, None),
    (-80.026, 1.2, (1.73089, 54.45)),
    (16.544, 3.02, None),  # 10
    (-55.279, 1.2, (1.64209, 33.33)),
    (15.66, 3.07, (1.8613, 33.03)),
    (-74.942, 5.01, None),
    (0.0, 8.0, None),  # 14: stop
    (71.138, 2.96, (1.488, 70.2)),  # 15
    (-63.595, 0.1, None),
    (117.51, 4.0, (1.68743, 56.22)),
    (-15.265, 1.2, (1.85801, 27.46)),
    (-32.758, 0.1, None),
    (39.116, 1.2, (1.60188, 60.4)),  # 20
    (14.742, 26.28, None),
    (-25.495, 1.2, (1.49563, 69.29)),
    (40.0, 4.5, (1.83692, 43.46)),
    (-36.907, 19.47, None),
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
