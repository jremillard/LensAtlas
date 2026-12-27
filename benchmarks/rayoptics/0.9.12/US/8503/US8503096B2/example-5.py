"""US8503096B2/example-5: camera lens, 7 elements, 50 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 50 / 1.85
HALF_FIELD = 12.0593

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.3911, 8.7, (1.86727, 41.4)),  # 1
    (106.0505, 0.3, None),
    (22.3412, 1.96, (1.60227, 34.4)),
    (15.1948, 11.1202, None),
    (0.0, 5.75, None),  # 5: stop
    (-18.2099, 1.15, (1.79315, 23.8)),
    (45.7864, 1.4908, None),
    (63.0585, 6.454, (1.883, 40.8)),
    (-24.2775, 0.1, None),
    (49.1947, 4.9, (1.883, 40.8)),  # 10
    (1674.4305, 2.5, None),
    (-220.097, 0.98, (1.60463, 34.1)),
    (23.5913, 11.6581, None),
    (78.4936, 3.2966, (1.883, 40.8)),
    (-51.5684, 25.618224, None),  # 15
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
