"""US11480774B2/example-2: camera lens, 9 elements, 82.48 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.48 / 1.86
HALF_FIELD = 14.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (103.406, 3.5, (1.6516, 58.5)),  # 1
    (1155.186, 0.5, None),
    (52.833, 4.34, (1.497, 81.5)),
    (140.084, 7.96, None),
    (34.258, 5.88, (1.59522, 67.7)),  # 5
    (189.23, 2.21, None),
    (1168.433, 1.5, (1.69895, 30.1)),
    (28.297, 10.57, None),
    (0.0, 2.29, None),  # 9: stop
    (230.601, 1.3, (1.72047, 34.7)),  # 10
    (43.406, 3.9, (1.90043, 37.4)),
    (-159.612, 3.01, None),
    (-72.8, 1.15, (1.72916, 54.7)),
    (43.884, 8.88, None),
    (60.674, 7.82, (1.804, 46.5)),  # 15
    (-51.099, 15.13, None),
    (-33.223, 1.7, (1.84666, 23.8)),
    (-69.22, 16.84, None),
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
