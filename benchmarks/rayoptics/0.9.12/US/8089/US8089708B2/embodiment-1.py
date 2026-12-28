"""US8089708B2/embodiment-1: camera lens, 8 elements, 18.4 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 18.4 / 1.41
HALF_FIELD = 25.195

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (145.5187, 1.0, (1.6398, 34.47)),  # 1
    (15.4491, 5.3679, None),
    (19.0803, 4.172, (1.816, 46.62)),
    (-97.5071, 0.681, None),
    (12.5873, 2.9537, (1.883, 40.76)),  # 5
    (25.8743, 1.3636, (1.58144, 40.75)),
    (8.424, 4.1109, None),
    (0.0, 3.8528, None),  # 8: stop
    (-8.4657, 0.8, (1.84666, 23.78)),
    (29.538, 3.9532, (1.6968, 55.53)),  # 10
    (-12.2593, 0.2, None),
    (-5668.6643, 2.871, (1.883, 40.76)),
    (-25.4387, 0.2, None),
    (30.3775, 3.0034, (1.883, 40.76)),
    (-352.0344, 7.5, None),  # 15
    (0.0, 1.0, (1.5168, 64.1)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),  # 20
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
