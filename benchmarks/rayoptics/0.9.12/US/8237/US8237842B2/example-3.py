"""US8237842B2/example-3: wide-angle lens, 6 elements, 10 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 10 / 2
HALF_FIELD = 75.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.96976, 5.27549, (1.882997, 40.766)),  # 1
    (20.27548, 11.03457, None),
    (0.0, 4.39624, (1.5168, 64.103)),
    (12.0589, 9.67174, None),
    (46.09022, 13.62836, (1.92286, 20.881)),  # 5
    (-46.09022, 2.63775, None),
    (0.0, 2.85756, None),  # 7: stop
    (0.0, 3.95662, (1.945944, 17.984)),
    (15.2154, 15.38685, (1.712995, 53.868)),
    (-27.6027, 0.43962, None),  # 10
    (34.72989, 10.99061, (1.882997, 40.766)),
    (0.0, 18.57039, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
