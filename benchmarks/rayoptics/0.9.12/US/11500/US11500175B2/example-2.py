"""US11500175B2/example-2: telephoto lens, 14 elements, 150 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 150 / 1.85
HALF_FIELD = 8.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (156.397, 8.7, (1.618, 63.4)),  # 1
    (-596.93, 0.15, None),
    (98.758, 7.6, (1.618, 63.4)),
    (349.28, 0.15, None),
    (62.12, 17.1, (1.43875, 94.7)),  # 5
    (-153.681, 2.7, (1.738, 32.3)),
    (126.09, 0.3, None),
    (46.522, 9.3, (1.497, 81.5)),
    (138.993, 1.5, None),
    (128.047, 4.9, (1.95906, 17.5)),  # 10
    (552.619, 0.1, None),
    (124.485, 2.0, (1.83481, 42.7)),
    (32.185, 6.1, None),
    (1000.738, 1.8, (1.804, 46.6)),
    (42.828, 12.9, None),  # 15
    (0.0, 4.9, None),  # 16: stop
    (-121.55, 2.5, (1.84666, 23.8)),
    (-83.173, 31.5, None),
    (81.632, 1.8, (1.84666, 23.8)),
    (42.177, 7.8, (1.6968, 55.5)),  # 20
    (1000.983, 0.15, None),
    (62.883, 6.5, (1.6968, 55.5)),
    (-407.497, 1.0, None),
    (262.582, 5.4, (1.85025, 30.1)),
    (-80.645, 1.9, (1.76385, 48.5)),  # 25
    (52.606, 26.23, None),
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
