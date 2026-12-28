"""US10228534B2/example-3: telephoto lens, 15 elements, 584.98 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 584.98 / 4.12
HALF_FIELD = 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (302.631, 13.68, (1.53172, 48.8)),  # 1
    (-1528.554, 150.0, None),
    (111.159, 17.83, (1.43387, 95.1)),
    (-262.152, 0.3, None),
    (-272.66, 3.8, (1.738, 32.3)),  # 5
    (128.018, 0.5, None),
    (82.578, 13.73, (1.43387, 95.1)),
    (648.537, 62.47, None),
    (0.0, 1.5, None),  # 9: stop
    (74.152, 9.64, (1.80809, 22.8)),  # 10
    (-92.697, 1.5, (1.90315, 29.8)),
    (56.781, 48.06, None),
    (100.319, 1.8, (1.80809, 22.8)),
    (56.27, 4.4, (1.90366, 31.3)),
    (157.977, 5.05, None),  # 15
    (69.858, 4.69, (1.85478, 24.8)),
    (-79.548, 1.62, (1.76385, 48.5)),
    (39.816, 2.99, None),
    (-78.851, 1.57, (1.91082, 35.3)),
    (119.107, 3.02, None),  # 20
    (122.941, 4.72, (1.51633, 64.1)),
    (-49.179, 2.56, None),
    (-43.755, 1.7, (1.76385, 48.5)),
    (-95.999, 22.67, None),
    (218.669, 8.46, (1.738, 32.3)),  # 25
    (-43.667, 1.9, (1.92286, 18.9)),
    (-79.787, 85.94, None),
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
