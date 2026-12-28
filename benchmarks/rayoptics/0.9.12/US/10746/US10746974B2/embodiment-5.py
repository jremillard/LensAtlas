"""US10746974B2/embodiment-5: telephoto lens, 16 elements, 588 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 588 / 4.12
HALF_FIELD = 2.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (222.557, 15.51, (1.437, 95.1)),  # 1
    (-3824.156, 175.33, None),
    (134.212, 14.56, (1.437, 95.1)),
    (-221.492, 1.6, (1.834, 37.34)),
    (227.294, 0.15, None),  # 5
    (89.69, 10.58, (1.437, 95.1)),
    (390.632, 45.04, None),
    (72.359, 4.31, (1.84666, 23.88)),
    (120.365, 0.15, None),
    (94.171, 2.0, (1.8042, 46.5)),  # 10
    (39.335, 9.66, (1.437, 95.1)),
    (224.353, 6.34, None),
    (0.0, 3.46, None),  # 13: stop
    (424.882, 1.6, (1.59349, 67)),
    (61.828, 36.05, None),  # 15
    (235.251, 1.5, (1.89286, 20.36)),
    (45.626, 5.13, (1.738, 32.26)),
    (-271.653, 1.0, None),
    (76.505, 3.93, (1.80518, 25.46)),
    (-115.862, 1.3, (1.59349, 67)),  # 20
    (42.193, 4.09, None),
    (-98.62, 1.3, (1.816, 46.62)),
    (88.001, 3.82, None),
    (71.537, 2.98, (1.85478, 24.8)),
    (-1313.72, 45.91, None),  # 25
    (91.008, 9.19, (1.66565, 35.64)),
    (-79.552, 1.5, (1.89286, 20.36)),
    (286.749, 5.0, None),
    (0.0, 2.2, (1.51633, 64.14)),
    (0.0, 60.35, None),  # 30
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
