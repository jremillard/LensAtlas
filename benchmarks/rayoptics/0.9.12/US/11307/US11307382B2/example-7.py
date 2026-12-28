"""US11307382B2/example-7: camera lens, 13 elements, 82.79 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.79 / 1.86
HALF_FIELD = 14.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (117.345, 3.86, (1.60311, 60.6)),  # 1
    (-1761.216, 0.15, None),
    (40.828, 6.33, (1.497, 81.5)),
    (158.671, 9.37, None),
    (35.845, 3.99, (1.59282, 68.6)),  # 5
    (76.461, 1.43, None),
    (421.299, 1.2, (1.69895, 30.1)),
    (29.235, 10.28, None),
    (0.0, 2.28, None),  # 9: stop
    (85.074, 1.2, (1.85478, 24.8)),  # 10
    (48.139, 3.42, (1.91082, 35.3)),
    (-314.625, 1.48, None),
    (760.079, 1.2, (1.69895, 30.1)),
    (55.173, 2.93, None),
    (-218.16, 2.72, (1.92286, 20.9)),  # 15
    (-37.679, 1.0, (1.72047, 34.7)),
    (44.097, 2.72, None),
    (57.038, 5.27, (1.66998, 39.3)),
    (-70.744, 1.6, None),
    (-36.896, 1.4, (1.57501, 41.5)),  # 20
    (93.293, 0.42, None),
    (47.909, 9.45, (1.7725, 49.6)),
    (-47.516, 9.77, None),
    (-29.905, 1.6, (1.84666, 23.8)),
    (-59.414, 16.257906, None),  # 25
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
