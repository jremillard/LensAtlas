"""US9519124B2/example-4: telephoto lens, 18 elements, 293.997 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 293.997 / 4.08
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (200.204, 6.5, (1.48749, 70.23)),  # 1
    (9652.008, 8.7, None),
    (63.0, 12.0, (1.48749, 70.23)),
    (3218.044, 2.0, (1.7725, 49.6)),
    (235.889, 26.2, None),  # 5
    (61.098, 2.0, (1.8044, 39.59)),
    (35.228, 10.0, (1.43875, 94.93)),
    (627.672, 1.15, None),
    (43.917, 7.3, (1.43875, 94.93)),
    (-180.158, 2.0, (1.755, 52.32)),  # 10
    (54.327, 4.1, None),
    (1178.201, 3.5, (1.84666, 23.78)),
    (-236.625, 12.2, None),
    (0.0, 9.501, None),  # 14: stop
    (373.021, 2.2, (1.84666, 23.78)),  # 15
    (-431.226, 0.1, None),
    (-431.226, 0.9, (1.755, 52.32)),
    (28.506, 16.859, None),
    (26.482, 1.0, (1.92286, 18.9)),
    (20.008, 4.9, (1.57135, 52.95)),  # 20
    (49.324, 3.0, None),
    (550.613, 3.3, (1.84666, 23.78)),
    (-28.366, 0.1, None),
    (-28.366, 0.9, (1.7725, 49.6)),
    (35.172, 3.848, None),  # 25
    (-44.584, 0.8, (1.72916, 54.68)),
    (-505.483, 3.3, None),
    (92.99, 5.0, (1.6398, 34.46)),
    (-41.237, 13.53, None),
    (80.683, 8.1, (1.53172, 48.84)),  # 30
    (-41.265, 1.5, (1.92286, 18.9)),
    (-101.115, 32.898112, None),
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
