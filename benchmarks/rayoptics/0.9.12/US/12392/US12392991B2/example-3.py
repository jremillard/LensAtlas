"""US12392991B2/example-3: telephoto lens, 16 elements, 131 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 131 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (94.549, 5.77, (1.92286, 20.9)),  # 1
    (195.625, 0.2, None),
    (60.642, 10.59, (1.497, 81.5)),
    (341.785, 0.2, None),
    (49.687, 10.32, (1.497, 81.5)),  # 5
    (240.913, 2.5, (1.77047, 29.7)),
    (34.682, 3.19, None),
    (47.542, 10.5, (1.497, 81.5)),
    (-109.842, 2.0, (1.95375, 32.3)),
    (-479.909, 3.5, None),  # 10
    (0.0, 3.05, None),  # 11: stop
    (-925.883, 1.6, (1.59349, 67)),
    (38.997, 22.18, None),
    (124.81, 1.3, (1.8081, 22.8)),
    (27.897, 6.15, (1.883, 40.8)),  # 15
    (-553.811, 2.0, None),
    (195.915, 3.98, (1.8081, 22.8)),
    (-46.407, 1.2, (1.72342, 38)),
    (39.388, 2.84, None),
    (-800.989, 1.25, (1.84666, 23.8)),  # 20
    (94.152, 2.0, None),
    (38.004, 9.78, (1.56384, 60.7)),
    (-65.608, 7.6, None),
    (-50.619, 1.65, (1.48749, 70.2)),
    (62.722, 0.2, None),  # 25
    (47.145, 7.54, (1.8081, 22.8)),
    (-114.41, 7.29, None),
    (-35.06, 2.98, (1.90366, 31.3)),
    (-70.011, 12.25, None),
    (0.0, 1.5, (1.51633, 64.1)),  # 30
    (0.0, 0.4, None),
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
