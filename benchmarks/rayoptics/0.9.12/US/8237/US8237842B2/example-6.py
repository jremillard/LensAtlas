"""US8237842B2/example-6: wide-angle lens, 6 elements, 10 mm, f/2. RayOptics 0.9.12.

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
    (63.29116, 5.21748, (1.788074, 46.571)),  # 1
    (15.65243, 14.89999, None),
    (78.71576, 4.3479, (1.508385, 64.14)),
    (12.92904, 6.86592, None),
    (36.3369, 16.81893, (1.817226, 23.778)),  # 5
    (-36.3369, 0.43479, None),
    (0.0, 2.17395, None),  # 7: stop
    (0.0, 4.3479, (1.817226, 23.778)),
    (13.60496, 13.41992, (1.684734, 55.535)),
    (-30.06466, 0.86958, None),  # 10
    (39.66773, 8.69579, (1.788074, 46.571)),
    (0.0, 19.73552, None),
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
