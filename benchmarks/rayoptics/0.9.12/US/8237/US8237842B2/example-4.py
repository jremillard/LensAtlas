"""US8237842B2/example-4: wide-angle lens, 6 elements, 10 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 10 / 2
HALF_FIELD = 74.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.26376, 5.26332, (1.772499, 49.599)),  # 1
    (15.90444, 14.91274, None),
    (63.02606, 4.3861, (1.5168, 64.119)),
    (13.16049, 5.87737, None),
    (0.0, 0.92108, None),  # 5
    (39.16568, 15.13204, (1.84666, 23.778)),
    (-39.16568, 0.43861, None),
    (0.0, 3.07027, None),  # 8: stop
    (-99.87062, 4.3861, (1.92286, 18.897)),
    (14.74168, 13.72849, (1.772499, 49.599)),  # 10
    (-27.63638, 0.87722, None),
    (35.64934, 8.7722, (1.804, 46.571)),
    (0.0, 20.91381, None),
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
