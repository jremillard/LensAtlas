"""US11467385B2/example-5: camera lens, 15 elements, 87.51 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 87.51 / 2.92
HALF_FIELD = 13.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (237.159, 3.97, (1.59522, 67.7)),  # 1
    (-138.265, 0.14, None),
    (70.172, 4.92, (1.59522, 67.7)),
    (-213.463, 1.27, None),
    (-136.032, 1.19, (1.8081, 22.8)),  # 5
    (184.319, 0.19, None),
    (31.946, 4.06, (1.8081, 22.8)),
    (26.285, 1.23, None),
    (33.957, 4.15, (1.59522, 67.7)),
    (2307.01, 0.94, None),  # 10
    (-309.389, 0.99, (1.883, 40.8)),
    (31.039, 5.19, None),
    (-63.445, 0.84, (1.76385, 48.5)),
    (42.029, 3.79, (1.8081, 22.8)),
    (-93.464, 31.4, None),  # 15
    (0.0, 3.0, None),  # 16: stop
    (925.313, 5.66, (1.48749, 70.2)),
    (-36.874, 3.01, None),
    (42.04, 5.55, (1.6516, 58.5)),
    (-70.827, 1.1, (1.963, 24.1)),  # 20
    (-144.265, 1.74, None),
    (-42.225, 1.13, (1.734, 51.5)),
    (61.187, 7.78, None),
    (1917.613, 4.8, (1.76385, 48.5)),
    (-36.897, 27.29, None),  # 25
    (-50.032, 4.0, (2.00069, 25.5)),
    (124.454, 0.02, None),
    (110.649, 4.55, (1.48749, 70.2)),
    (-254.409, 21.52, None),
    (0.0, 1.5, (1.51633, 64.1)),  # 30
    (0.0, 0.5, None),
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
