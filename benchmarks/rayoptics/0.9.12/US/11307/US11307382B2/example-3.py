"""US11307382B2/example-3: camera lens, 8 elements, 82.5 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.5 / 1.86
HALF_FIELD = 14.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.147, 5.1, (1.59349, 67)),  # 1
    (299.28, 0.15, None),
    (39.761, 4.86, (1.497, 81.5)),
    (83.75, 6.0, None),
    (31.094, 5.4, (1.59282, 68.6)),  # 5
    (93.251, 0.77, None),
    (179.792, 1.2, (1.738, 32.3)),
    (24.594, 11.37, None),
    (0.0, 9.93, None),  # 9: stop
    (77.264, 2.23, (1.804, 46.5)),  # 10
    (-506.205, 2.29, None),
    (-135.339, 1.0, (1.8061, 33.3)),
    (38.836, 1.52, None),
    (38.263, 11.32, (1.74077, 27.8)),
    (-48.146, 10.27, None),  # 15
    (-28.29, 1.6, (1.84666, 23.8)),
    (-134.602, 14.437781, None),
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
