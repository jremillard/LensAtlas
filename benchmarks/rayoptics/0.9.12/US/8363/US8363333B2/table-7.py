"""US8363333B2/table-7: camera lens, 13 elements, 88 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 88 / 2.9
HALF_FIELD = 21.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.475, 4.2, (1.834, 37.3)),  # 1
    (33.521, 16.359, None),
    (826.773, 4.048, (1.8042, 46.5)),
    (-189.499, 1.165, None),
    (127.303, 3.745, (1.72916, 54.7)),  # 5
    (1173.435, 0.1, None),
    (61.131, 4.369, (1.48749, 70.4)),
    (176.636, 4.0, None),
    (-236.104, 1.5, (1.651, 56.2)),
    (47.633, 6.757, None),  # 10
    (-56.188, 2.7, (1.6398, 34.6)),
    (49.654, 11.371, (1.834, 37.3)),
    (-49.586, 19.052, None),
    (0.0, 30.688, None),  # 14: stop
    (169.303, 5.062, (1.497, 81.6)),  # 15
    (-75.857, 0.1, None),
    (71.42, 6.892, (1.618, 63.4)),
    (-70.655, 4.0, (1.84666, 23.8)),
    (2036.631, 2.0, None),
    (147.175, 1.5, (1.744, 44.9)),  # 20
    (41.197, 2.339, None),
    (81.525, 2.0, (1.6968, 55.5)),
    (48.057, 1.828, None),
    (45.627, 5.545, (1.80518, 25.5)),
    (88.884, 67.98655, None),  # 25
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
