"""US12831104B2/example-1: camera lens, 15 elements, 87 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 87 / 1.42
HALF_FIELD = 14.1425

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.6342, 5.43, (1.9591, 17.47)),  # 1
    (132.1539, 0.116, None),
    (55.3642, 5.244, (2.001, 29.13)),
    (89.6665, 0.1, None),
    (40.4445, 8.778, (1.5503, 75.49)),  # 5
    (140.0, 1.2, (1.8548, 24.8)),
    (29.5861, 5.36, None),
    (63.3783, 1.2, (1.9229, 20.88)),
    (31.8132, 0.1, None),
    (31.2943, 8.078, (1.7292, 54.67)),  # 10
    (237.3897, 2.787, None),
    (0.0, 1.5, None),  # 12: stop
    (438.34, 1.2, (1.5163, 64.14)),
    (38.4472, 19.979, None),
    (-65.9934, 1.2, (1.7783, 23.91)),  # 15
    (39.9168, 8.673, (1.804, 46.53)),
    (-723.3882, 0.1, None),
    (70.0, 9.587, (1.816, 46.62)),
    (-124.9732, 0.1, None),
    (135.5192, 4.257, (1.9591, 17.47)),  # 20
    (-631.3761, 2.293, None),
    (-255.5306, 1.2, (1.6989, 30.13)),
    (1196.1373, 10.82, None),
    (148.6618, 10.553, (1.9591, 17.47)),
    (-40.7482, 1.0, (1.8929, 20.36)),  # 25
    (-348.6817, 5.247, None),
    (-43.6865, 1.2, (1.7783, 23.91)),
    (-175.9036, 9.113, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 0.996913, None),  # 30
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
