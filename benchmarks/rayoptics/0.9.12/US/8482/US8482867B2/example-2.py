"""US8482867B2/example-2: camera lens, 9 elements, 44.78 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 44.78 / 1.84
HALF_FIELD = 14.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.872, 3.96, (1.816, 46.62)),  # 1
    (-590.823, 0.1, None),
    (21.656, 3.5, (1.60311, 60.64)),
    (35.232, 2.46, None),
    (140.222, 1.0, (1.64769, 33.79)),  # 5
    (17.832, 5.47, None),
    (-22.616, 1.0, (1.58144, 40.75)),
    (89.969, 2.05, None),
    (0.0, 2.01, None),  # 9: stop
    (-178.438, 3.03, (1.7725, 49.6)),  # 10
    (-25.617, 3.73, None),
    (22.919, 3.5, (1.4565, 90.27)),
    (328.581, 11.88, None),
    (-127.951, 3.2, (1.8, 29.84)),
    (67.776, 3.43, (1.7725, 49.6)),  # 15
    (-34.18, 6.45, None),
    (-16.934, 1.0, (1.51742, 52.43)),
    (-33.85, 8.99, None),
    (0.0, 0.65, (1.51633, 64.14)),
    (0.0, 0.85, None),  # 20
    (0.0, 0.82, (1.54424, 70.86)),
    (0.0, 0.76, (1.513, 61.08)),
    (0.0, 1.08, (1.54424, 70.86)),
    (0.0, 0.45, None),
    (0.0, 0.8, (1.507, 63.38)),  # 25
    (0.0, 0.75, None),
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
