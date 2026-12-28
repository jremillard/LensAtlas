"""US8089708B2/embodiment-3: camera lens, 10 elements, 18.4 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 18.4 / 1.41
HALF_FIELD = 25.145

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-188.2024, 0.8, (1.72916, 54.68)),  # 1
    (18.1673, 4.2292, None),
    (22.445, 5.3522, (1.7725, 49.6)),
    (-56.7984, 0.2, None),
    (21.4436, 2.4934, (1.834, 37.16)),  # 5
    (43.7411, 0.4192, None),
    (17.9535, 5.2572, (1.60311, 60.64)),
    (-15.4934, 0.8, (1.61293, 37)),
    (9.2953, 2.7, None),
    (0.0, 3.96, None),  # 10: stop
    (-7.6612, 0.8, (1.84666, 23.78)),
    (-72.7188, 3.0963, (1.883, 40.76)),
    (-12.3644, 0.2, None),
    (-51.3524, 2.5665, (1.816, 46.62)),
    (-20.0394, 0.2, None),  # 15
    (133.2347, 2.5741, (1.755, 52.32)),
    (-48.2728, 0.2, None),
    (37.5368, 2.7066, (1.72916, 54.68)),
    (-454.7809, 7.5, None),
    (0.0, 1.0, (1.5168, 64.1)),  # 20
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.5, None),  # 25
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
