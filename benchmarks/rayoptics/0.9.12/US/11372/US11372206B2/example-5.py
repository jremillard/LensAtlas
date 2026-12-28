"""US11372206B2/example-5: camera lens, 17 elements, 99.75 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 99.75 / 2.92
HALF_FIELD = 12.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (143.802, 5.39, (1.6968, 55.5)),  # 1
    (-120.679, 0.2, None),
    (56.196, 3.79, (1.72916, 54.7)),
    (314.257, 1.38, None),
    (-255.844, 1.2, (1.92286, 18.9)),  # 5
    (220.01, 1.0, None),
    (57.172, 1.2, (1.95375, 32.3)),
    (31.056, 1.81, None),
    (31.982, 5.32, (1.59522, 67.7)),
    (-268.045, 1.74, None),  # 10
    (-103.641, 0.9, (1.804, 46.5)),
    (32.033, 5.37, None),
    (-85.685, 0.9, (1.51823, 58.9)),
    (38.727, 3.2, (1.95906, 17.5)),
    (225.083, 33.53, None),  # 15
    (0.0, 1.3, None),  # 16: stop
    (124.193, 5.74, (1.59522, 67.7)),
    (-47.911, 0.2, None),
    (55.941, 7.8, (1.59522, 67.7)),
    (-35.16, 0.94, (1.84666, 23.8)),  # 20
    (-89.24, 3.46, None),
    (-52.63, 0.99, (1.83481, 42.7)),
    (45.601, 12.37, None),
    (106.338, 6.96, (1.5927, 35.3)),
    (-36.345, 33.46, None),  # 25
    (-32.727, 3.51, (1.5927, 35.3)),
    (-23.215, 1.21, (2.00069, 25.5)),
    (-82.446, 3.17, None),
    (-32.333, 1.5, (1.673, 38.1)),
    (-42.156, 0.2, None),  # 30
    (-49.146, 4.74, (1.8515, 40.8)),
    (-29.414, 14.0, None),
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
