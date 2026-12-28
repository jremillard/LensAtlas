"""US11307391B2/embodiment-1: camera lens, 9 elements, 82.451 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 82.451 / 2.88
HALF_FIELD = 14.655

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.693, 5.728, (1.84666, 23.78)),  # 1
    (197.291, 0.398, None),
    (21.405, 6.088, (1.497, 81.61)),
    (-291.22, 1.0, (1.85478, 24.8)),
    (16.733, 4.978, None),  # 5
    (20.239, 4.416, (1.497, 81.61)),
    (-509.327, 1.816, None),
    (325.013, 1.0, (1.85478, 24.8)),
    (27.486, 4.548, None),
    (0.0, 7.124, None),  # 10: stop
    (308.154, 3.526, (1.85478, 24.8)),
    (-25.988, 1.969, None),
    (-41.452, 1.0, (1.5168, 64.2)),
    (59.331, 4.482, None),
    (-14.77, 1.0, (1.72916, 54.67)),  # 15
    (-34.465, 0.3, None),
    (57.18, 5.094, (1.5168, 64.2)),
    (-65.667, 21.534, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
