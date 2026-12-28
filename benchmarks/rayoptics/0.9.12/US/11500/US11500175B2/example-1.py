"""US11500175B2/example-1: telephoto lens, 13 elements, 131 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 131 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (193.557, 7.0, (1.618, 63.4)),  # 1
    (-361.412, 0.15, None),
    (91.656, 6.0, (1.618, 63.4)),
    (237.665, 0.15, None),
    (57.624, 15.3, (1.43875, 94.7)),  # 5
    (-144.282, 2.7, (1.8, 29.8)),
    (190.514, 0.15, None),
    (46.988, 6.9, (1.497, 81.5)),
    (116.289, 1.9, None),
    (136.733, 3.4, (1.95906, 17.5)),  # 10
    (971.695, 0.1, None),
    (110.549, 2.0, (1.8042, 46.5)),
    (34.395, 5.9, None),
    (-970.336, 1.8, (1.72916, 54.7)),
    (41.116, 12.35, None),  # 15
    (0.0, 27.2, None),  # 16: stop
    (572.156, 1.8, (1.85478, 24.8)),
    (46.877, 6.7, (1.76385, 48.5)),
    (-345.228, 0.15, None),
    (84.551, 5.6, (1.90043, 37.4)),  # 20
    (-160.008, 12.8, None),
    (-142.632, 5.8, (1.5927, 35.3)),
    (-38.358, 1.9, (1.53172, 48.8)),
    (146.61, 27.26, None),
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
