"""US8767319B2/example-3: camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 85 / 1.43
HALF_FIELD = 14.312

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.741, 11.5, (1.8042, 46.5)),  # 1
    (273.211, 0.15, None),
    (43.392, 9.0, (1.83481, 42.7)),
    (48.023, 5.082, None),
    (149.419, 2.0, (1.7552, 27.5)),  # 5
    (28.782, 15.17, None),
    (59.027, 4.0, (1.8042, 46.5)),
    (238.251, 1.993, None),
    (0.0, 5.691, None),  # 9: stop
    (-42.444, 1.5, (1.7552, 27.5)),  # 10
    (72.53, 3.793, None),
    (-149.425, 2.08, (1.90366, 31.3)),
    (-65.596, 0.15, None),
    (67.405, 6.8, (1.8042, 46.5)),
    (-60.737, 2.0, None),  # 15
    (-89.123, 1.2, (1.62004, 36.3)),
    (51.566, 3.622, None),
    (105.138, 10.7, (1.834, 37.4)),
    (-73.135, 39.35282, None),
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
