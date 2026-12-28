"""US11307382B2/example-2: camera lens, 7 elements, 82.5 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 82.5 / 1.86
HALF_FIELD = 14.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.698, 6.48, (1.6968, 55.5)),  # 1
    (13605.519, 6.2, None),
    (36.11, 5.12, (1.59282, 68.6)),
    (91.341, 1.95, None),
    (-905.701, 1.2, (1.6727, 32.1)),  # 5
    (31.425, 13.27, None),
    (0.0, 10.05, None),  # 7: stop
    (116.751, 2.92, (1.72916, 54.7)),
    (-117.67, 2.54, None),
    (-62.813, 1.0, (1.8, 29.8)),  # 10
    (60.998, 3.97, None),
    (66.454, 9.06, (1.95375, 32.3)),
    (-61.225, 19.52, None),
    (-33.369, 1.6, (1.78472, 25.7)),
    (-73.589, 16.344993, None),  # 15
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
