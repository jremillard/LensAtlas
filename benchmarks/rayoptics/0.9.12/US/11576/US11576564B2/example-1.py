"""US11576564B2/example-1: wide-angle lens, 6 elements, 1 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 23.2569
STOP = 7
EPD = 1 / 2.99
HALF_FIELD = 80.605

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.5814, 1.88815),  # 1
    (1.5512, 1.628, None),
    (-4.3467, 1.7675, 1.93429),
    (-4.3467, 0.9303, None),
    (0.0, 0.9303, 1.49557),  # 5
    (0.0, 0.0698, None),
    (0.0, 0.4884, None),  # 7: stop
    (8.712, 2.4187, 1.70442),
    (-5.6212, 0.3023, None),
    (8.3027, 1.535, 1.73234),  # 10
    (-2.935, 0.5582, 1.97189),
    (-22.1755, 0.6326, None),
    (3.149, 3.0234, 1.51825),
    (0.0, 0.0233, 1.515),
    (0.0, 0.814, 1.507),  # 15
    (0.0, 0.003047, None),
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
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
