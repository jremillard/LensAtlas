"""US7924510B2/example-2: camera lens, 6 elements, 5.74 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.74 / 1.5
HALF_FIELD = 27.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-19.7663, 0.67776, (1.7725, 49.6)),  # 1
    (6.9932, 2.76106, None),
    (0.0, 1.87921, (1.801, 35)),
    (-11.5477, 0.1009, None),
    (6.6151, 3.31055, (1.755, 52.3)),  # 5
    (-25.7487, 1.1598, None),
    (0.0, 0.50965, None),  # 7: stop
    (-7.6738, 0.60014, (1.92286, 18.9)),
    (7.6738, 0.58827, None),
    (-48.1189, 2.4393, (1.83481, 42.7)),  # 10
    (-7.1134, 0.1, None),
    (9.1161, 2.60791, (1.755, 52.3)),
    (-27.3505, 5.360903, None),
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
