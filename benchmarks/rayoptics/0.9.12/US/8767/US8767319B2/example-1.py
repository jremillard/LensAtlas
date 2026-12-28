"""US8767319B2/example-1: camera lens, 10 elements, 85 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 85 / 1.45
HALF_FIELD = 14.333

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.231, 9.43, (1.62041, 60.3)),  # 1
    (281.169, 0.3, None),
    (39.221, 9.64, (1.804, 46.6)),
    (54.944, 3.708, None),
    (72.063, 2.09, (1.8061, 33.3)),  # 5
    (26.207, 17.306, None),
    (55.974, 2.31, (1.83481, 42.7)),
    (105.851, 2.814, None),
    (0.0, 5.935, None),  # 9: stop
    (-40.001, 1.2, (1.69895, 30.1)),  # 10
    (67.072, 5.137, None),
    (-426.237, 3.07, (1.883, 40.8)),
    (-71.448, 0.15, None),
    (71.673, 6.873, (1.72916, 54.7)),
    (-58.34, 1.7, None),  # 15
    (-66.6, 3.7, (1.90366, 31.3)),
    (-37.963, 1.69, (1.64769, 33.8)),
    (51.067, 2.267, None),
    (85.957, 6.0, (1.834, 37.2)),
    (-85.957, 41.049867, None),  # 20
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
