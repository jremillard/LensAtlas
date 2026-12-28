"""US11467385B2/example-3: camera lens, 15 elements, 87.55 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 87.55 / 2.92
HALF_FIELD = 13.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (114.017, 4.02, (1.83481, 42.7)),  # 1
    (-129.357, 1.22, None),
    (41.49, 4.73, (1.43875, 94.9)),
    (-152.883, 0.63, None),
    (-91.942, 0.7, (1.963, 24.1)),  # 5
    (120.327, 0.19, None),
    (33.297, 4.0, (1.43875, 94.9)),
    (-220.67, 0.26, None),
    (-1358.413, 0.98, (1.755, 52.3)),
    (23.285, 3.61, None),  # 10
    (-227.223, 0.99, (1.6393, 44.9)),
    (23.18, 3.58, (1.85896, 22.7)),
    (106.679, 13.83, None),
    (0.0, 0.48, None),
    (0.0, 25.22, None),  # 15: stop
    (75.913, 5.01, (1.497, 81.5)),
    (-49.042, 0.04, None),
    (44.446, 6.98, (1.497, 81.5)),
    (-38.982, 1.6, (1.62004, 36.3)),
    (-169.95, 7.91, None),  # 20
    (111.697, 2.72, (1.755, 52.3)),
    (23.318, 3.03, None),
    (32.386, 6.14, (2.001, 29.1)),
    (125.586, 1.3, (1.8081, 22.8)),
    (34.64, 7.32, None),  # 25
    (-25.35, 1.2, (1.59282, 68.6)),
    (-266.543, 0.51, None),
    (51.36, 8.18, (1.497, 81.5)),
    (-75.306, 25.12, None),
    (0.0, 1.5, (1.51633, 64.1)),  # 30
    (0.0, 0.37, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
