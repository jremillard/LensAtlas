"""US9775494B2/example-15: wide-angle lens, 4 elements, 1 mm, f/3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 3.57
HALF_FIELD = 59.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.6803, (1.883, 40.76)),  # 1
    (1.5386, 1.1825, None),
    (0.0, 0.6803, (1.51633, 64.14)),
    (0.0, 0.068, None),
    (0.0, 3.9405, (1.883, 40.76)),  # 5
    (0.0, 0.0, None),
    (0.0, 0.3052, None),  # 7: stop
    (5.2193, 1.3688, (1.7725, 49.6)),
    (-4.3467, 0.102, None),
    (0.0, 1.0204, (1.521, 65.13)),  # 10
    (0.0, 0.1361, None),
    (2.5755, 1.6909, (1.58913, 61.14)),
    (-2.0613, 0.5201, (1.95906, 17.47)),
    (-13.8236, 0.6296, None),
    (0.0, 0.5952, (1.51633, 64.14)),  # 15
    (0.0, 0.017, (1.513, 64)),
    (0.0, 0.6803, (1.61062, 50.49)),
    (0.0, -0.039718, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
