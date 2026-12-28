"""US8976458B2/embodiment-4: telephoto lens, 15 elements, 146.214 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 146.214 / 2.91
HALF_FIELD = 4.2187

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.9771, 6.2941, (1.84666, 23.8)),  # 1
    (141.5596, 12.794, None),
    (51.5399, 4.2699, (1.497, 81.6)),
    (131.3754, 0.2, None),
    (33.0663, 7.086, (1.497, 81.6)),  # 5
    (14424.7905, 1.6, (2.00069, 25.5)),
    (27.845, 5.8271, None),
    (41.8865, 3.2865, (1.59349, 67)),
    (212.4186, 2.0, None),
    (120.5972, 1.05, (1.7725, 49.6)),  # 10
    (43.1649, 14.1607, None),
    (0.0, 2.0, None),  # 12: stop
    (40.6911, 4.4295, (1.8042, 46.5)),
    (-26.1972, 1.0, (1.78472, 25.7)),
    (20.1466, 2.8135, None),  # 15
    (35.0753, 2.7552, (1.883, 40.8)),
    (-159.3937, 2.2604, None),
    (-64.8432, 1.2, (1.92286, 20.9)),
    (15.9692, 10.0245, (1.84666, 23.8)),
    (-16.174, 0.8, (1.8042, 46.5)),  # 20
    (34.3622, 5.2604, None),
    (2369.5961, 2.8468, (1.84666, 23.8)),
    (-23.3797, 1.0, (1.48749, 70.4)),
    (-104.0268, 11.9632, None),
    (-24.7194, 1.8369, (1.48749, 70.4)),  # 25
    (-18.4664, 29.7992, None),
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
