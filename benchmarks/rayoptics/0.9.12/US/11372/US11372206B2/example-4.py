"""US11372206B2/example-4: camera lens, 15 elements, 99.3 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 99.3 / 2.92
HALF_FIELD = 12.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (159.686, 4.4, (1.804, 46.5)),  # 1
    (-161.368, 0.2, None),
    (45.012, 4.12, (1.755, 52.3)),
    (121.651, 2.04, None),
    (-201.515, 1.2, (1.89286, 20.4)),  # 5
    (102.603, 1.41, None),
    (84.89, 0.97, (2.001, 29.1)),
    (28.65, 0.52, None),
    (29.222, 6.49, (1.83481, 42.7)),
    (-238.917, 1.54, None),  # 10
    (227.73, 1.0, (1.95375, 32.3)),
    (34.625, 3.66, None),
    (-85.745, 1.0, (1.72, 46)),
    (33.107, 4.37, (1.95906, 17.5)),
    (1872.863, 30.14, None),  # 15
    (0.0, 0.68, None),  # 16: stop
    (120.208, 4.94, (1.59522, 67.7)),
    (-50.412, 2.74, None),
    (54.708, 6.46, (1.48749, 70.2)),
    (-34.258, 1.1, (1.84666, 23.8)),  # 20
    (-68.301, 1.94, None),
    (-48.064, 1.1, (1.83481, 42.7)),
    (58.225, 12.73, None),
    (183.255, 6.51, (1.60342, 38)),
    (-36.485, 43.62, None),  # 25
    (-63.376, 1.5, (1.95906, 17.5)),
    (-524.534, 0.54, None),
    (-181.278, 2.0, (2.001, 29.1)),
    (-1831.006, 11.1, None),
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
