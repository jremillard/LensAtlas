"""US9158096B2/table-9: telephoto lens, 10 elements, 44.72 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 44.72 / 1.8
HALF_FIELD = 6.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.904, 1.0, (1.8042, 46.5)),  # 1
    (21.194, 0.268, None),
    (21.595, 5.244, (1.48749, 70.4)),
    (146.538, 0.2, None),
    (27.584, 3.464, (1.497, 81.6)),  # 5
    (72.574, 0.2, None),
    (15.101, 5.6, (1.497, 81.6)),
    (43.146, 0.66, None),
    (17.391, 1.0, (1.7859, 44.2)),
    (9.425, 4.164, None),  # 10
    (11.284, 4.745, (1.6516, 58.5)),
    (127.77, 2.0, None),
    (895.554, 2.8, (1.83481, 42.7)),
    (-11.414, 0.8, (1.744, 44.8)),
    (7.719, 3.606, None),  # 15
    (0.0, 1.516, None),  # 16: stop
    (-491.963, 0.8, (1.804, 46.6)),
    (12.328, 2.216, (1.697, 48.5)),
    (-17.514, 7.5, None),
    (0.0, 1.05, (1.51633, 64.1)),  # 20
    (0.0, 2.606184, None),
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
