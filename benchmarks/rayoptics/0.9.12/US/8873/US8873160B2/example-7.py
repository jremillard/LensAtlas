"""US8873160B2/example-7: telephoto lens, 13 elements, 59.76 mm, f/3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 59.76 / 3.52
HALF_FIELD = 10.67

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-133.266, 4.5, (1.68542, 43.61)),  # 1
    (-33.934, 0.1, None),
    (50.701, 3.59, (1.64858, 57.91)),
    (-133.433, 1.3, None),
    (-32.534, 1.6, (1.84666, 23.78)),  # 5
    (-159.283, 0.1, None),
    (33.63, 4.06, (1.488, 70.2)),
    (-43.171, 0.46, None),
    (-32.752, 1.2, (1.77033, 49.87)),
    (19.603, 3.02, None),  # 10
    (-23.392, 1.2, (1.65686, 46.71)),
    (19.637, 3.07, (1.85035, 31.61)),
    (-26.582, 8.11, None),
    (0.0, 3.33, None),  # 14: stop
    (318.449, 2.96, (1.488, 70.2)),  # 15
    (-35.608, 0.1, None),
    (-1399.57, 4.0, (1.68119, 56.47)),
    (-14.673, 1.2, (1.84667, 23.78)),
    (-30.191, 1.33, None),
    (25.206, 1.2, (1.48802, 70.2)),  # 20
    (13.335, 30.91, None),
    (-32.526, 1.2, (1.62882, 58.89)),
    (62.237, 4.5, (1.5559, 44.92)),
    (-19.977, 17.54, None),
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
