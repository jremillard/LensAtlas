"""US8503096B2/example-2: camera lens, 7 elements, 30.036 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.036 / 1.85
HALF_FIELD = 19.4978

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.3006, 3.93, (1.83481, 42.7)),  # 1
    (89.4649, 0.15, None),
    (16.073, 1.0451, (1.50846, 56.3)),
    (9.7227, 5.5268, None),
    (0.0, 4.5341, None),  # 5: stop
    (-11.0948, 0.7, (1.78045, 24.1)),
    (60.9912, 0.92, None),
    (85.1352, 3.7775, (1.883, 40.8)),
    (-15.843, 0.1, None),
    (56.4831, 2.8, (1.883, 40.8)),  # 10
    (-56.0334, 1.5, None),
    (-455.8043, 0.8053, (1.67347, 28.7)),
    (18.0168, 6.98, None),
    (50.8554, 3.9051, (1.883, 40.8)),
    (-41.0073, 18.404867, None),  # 15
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
