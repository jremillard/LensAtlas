"""US8767319B2/example-4: camera lens, 10 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 85 / 1.43
HALF_FIELD = 14.418

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.198, 10.315, (1.834, 37.4)),  # 1
    (327.344, 0.15, None),
    (41.681, 8.179, (1.90366, 31.3)),
    (68.701, 2.081, None),
    (113.319, 3.181, (1.84666, 23.8)),  # 5
    (28.999, 8.083, None),
    (113.963, 2.0, (1.84666, 23.8)),
    (48.226, 12.462, None),
    (59.704, 4.038, (1.8042, 46.5)),
    (-581.028, 3.379, None),  # 10
    (-53.503, 1.25, (1.7552, 27.5)),
    (108.784, 2.972, None),
    (0.0, 5.557, None),  # 13: stop
    (-119.44, 2.052, (1.8042, 46.5)),
    (-64.727, 0.65, None),  # 15
    (76.704, 7.612, (1.83481, 42.7)),
    (-105.687, 2.52, None),
    (-80.068, 2.164, (1.58144, 40.9)),
    (54.853, 3.385, None),
    (120.062, 8.399, (1.83481, 42.7)),  # 20
    (-72.076, 39.349115, None),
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
