"""US8767319B2/example-2: camera lens, 10 elements, 85 mm, f/1.45. RayOptics 0.9.12.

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
HALF_FIELD = 14.272

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.087, 10.1, (1.62299, 58.1)),  # 1
    (368.515, 3.194, None),
    (47.473, 9.0, (1.83481, 42.7)),
    (73.939, 3.786, None),
    (164.321, 2.5, (1.8061, 33.3)),  # 5
    (29.606, 15.69, None),
    (56.641, 3.52, (1.72916, 54.7)),
    (205.821, 2.181, None),
    (0.0, 5.982, None),  # 9: stop
    (-38.67, 1.2, (1.68893, 31.2)),  # 10
    (68.753, 5.446, None),
    (-137.34, 3.11, (1.8042, 46.5)),
    (-55.396, 0.15, None),
    (77.865, 8.0, (1.7725, 49.7)),
    (-58.203, 2.0, None),  # 15
    (-58.256, 3.3, (1.90366, 31.3)),
    (-36.511, 1.2, (1.62004, 36.3)),
    (55.467, 2.612, None),
    (93.747, 5.53, (1.83481, 42.7)),
    (-83.109, 41.131907, None),  # 20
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
