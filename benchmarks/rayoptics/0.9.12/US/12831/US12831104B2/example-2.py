"""US12831104B2/example-2: camera lens, 12 elements, 84.853 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 84.853 / 1.85
HALF_FIELD = 14.001

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.5903, 6.716, (1.8081, 22.76)),  # 1
    (250.0, 4.134, None),
    (54.4191, 3.242, (1.7725, 49.6)),
    (87.8376, 0.1, None),
    (42.6165, 6.392, (1.456, 91.37)),  # 5
    (-1029.0613, 1.2, (2.0007, 25.46)),
    (30.7264, 7.02, None),
    (33.1538, 7.106, (1.4978, 82.57)),
    (2847.8763, 2.046, None),
    (0.0, 1.5, None),  # 10: stop
    (1361.3846, 1.2, (1.553, 55.07)),
    (35.8243, 11.802, None),
    (105.7816, 1.2, (1.8052, 25.46)),
    (30.0129, 5.549, (1.7292, 54.67)),
    (177.6261, 7.465, None),  # 15
    (70.0, 6.745, (2.0007, 25.46)),
    (-91.9564, 6.374, None),
    (135.9285, 1.2, (1.673, 38.26)),
    (50.2105, 7.839, None),
    (85.3901, 2.439, (2.001, 29.13)),  # 20
    (157.8735, 6.189, None),
    (-36.1082, 4.843, (1.8081, 22.76)),
    (-200.0, 9.15, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 0.999942, None),  # 25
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
