"""US8587877B2/table-5: wide-angle lens, 10 elements, 8.007 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 8.007 / 3.61
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.961, 2.0, (1.72916, 54.7)),  # 1
    (15.372, 10.58, None),
    (0.0, 1.5, (1.48749, 70.4)),
    (10.211, 7.841, None),
    (-19.482, 1.0, (1.48749, 70.4)),  # 5
    (29.757, 2.332, (1.76182, 26.6)),
    (-27.431, 0.15, None),
    (27.364, 1.663, (1.84666, 23.8)),
    (-124.052, 0.15, None),
    (12.742, 2.441, (1.6398, 34.6)),  # 10
    (-15.336, 1.041, (1.84666, 23.8)),
    (13.429, 1.6, None),
    (0.0, 1.6, None),  # 13: stop
    (-298.95, 0.6, (1.84666, 23.8)),
    (11.806, 3.182, (1.618, 63.4)),  # 15
    (-13.239, 4.65, None),
    (29.475, 3.835, (1.618, 63.4)),
    (-33.359, 15.421323, None),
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
