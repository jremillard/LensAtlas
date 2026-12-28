"""US10429609B2/embodiment-3: telephoto lens, 17 elements, 392.56 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 392.56 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (178.783, 15.2, (1.5927, 35.3)),  # 1
    (1415.744, 124.89, None),
    (108.327, 15.15, (1.43387, 95.1)),
    (-192.136, 0.15, None),
    (-197.207, 3.0, (1.85478, 24.8)),  # 5
    (76.176, 0.15, None),
    (73.738, 12.64, (1.43387, 95.1)),
    (13386.147, 11.63, None),
    (86.704, 5.89, (1.89286, 20.4)),
    (159.733, 33.1, None),  # 10
    (69.154, 2.3, (1.65412, 39.7)),
    (45.945, 1.53, None),
    (55.402, 8.24, (1.66672, 48.3)),
    (2426.623, 3.0, None),
    (0.0, 2.0, None),  # 15: stop
    (174.74, 2.0, (1.90366, 31.3)),
    (37.347, 4.13, (1.497, 81.5)),
    (52.89, 15.51, None),
    (87.342, 4.14, (1.84666, 23.8)),
    (403.419, 1.07, None),  # 20
    (95.943, 4.24, (1.85478, 24.8)),
    (-94.709, 1.5, (1.76385, 48.5)),
    (38.328, 6.23, None),
    (-80.394, 1.5, (1.76385, 48.5)),
    (109.369, 3.26, None),  # 25
    (72.385, 12.53, (1.673, 38.1)),
    (-32.147, 1.7, (1.59522, 67.7)),
    (-300.12, 0.15, None),
    (144.097, 9.42, (1.85478, 24.8)),
    (-34.206, 2.0, (1.89286, 20.4)),  # 30
    (1892.91, 0.16, None),
    (0.0, 2.2, (1.51633, 64.1)),
    (0.0, 61.34, None),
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
