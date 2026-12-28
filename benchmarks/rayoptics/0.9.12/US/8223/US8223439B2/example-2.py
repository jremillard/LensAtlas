"""US8223439B2/example-2: wide-angle lens, 11 elements, 15.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 15.5 / 2.8
HALF_FIELD = 87.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.5, 2.7, (1.83481, 42.7)),  # 1
    (18.8, 10.03, None),
    (83.55, 2.3, (1.48749, 70.2)),
    (12.582, 5.08, None),
    (527.335, 1.2, (1.43875, 95)),  # 5
    (26.822, 4.49, (1.8061, 33.3)),
    (-35.181, 0.5, None),
    (-36.979, 2.47, (1.56219, 44.5)),
    (-15.301, 3.36, (1.83495, 42.7)),
    (76.94, 6.97, None),  # 10
    (-58.118, 0.33, None),  # 11: stop
    (30.748, 7.12, (1.62401, 41.5)),
    (-40.99, 4.37, None),
    (324.265, 1.2, (1.834, 37.2)),
    (26.924, 4.11, (1.497, 81.5)),  # 15
    (-25.385, 0.11, None),
    (43.156, 5.75, (1.43875, 95)),
    (-14.973, 2.4, (1.8061, 33.3)),
    (-33.655, 40.773252, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
