"""US8237842B2/table-1: wide-angle lens, 6 elements, 10 mm, f/2. RayOptics 0.9.12.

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
HALF_FIELD = 77.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.61733, 5.11843, (1.863632, 40.766)),  # 1
    (19.67182, 5.46183, None),
    (38.11564, 4.98634, (1.863632, 40.766)),
    (12.86968, 9.39515, None),
    (42.74427, 14.83475, (1.904013, 17.984)),  # 5
    (-105.04955, 4.90516, None),
    (0.0, 0.42654, None),  # 7: stop
    (554.40139, 3.83882, (1.904013, 17.984)),
    (14.33586, 14.92874, (1.757942, 49.599)),
    (-28.51705, 0.42654, None),  # 10
    (34.708, 9.70419, (1.88704, 20.881)),
    (-577.5101, 21.11575, None),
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
