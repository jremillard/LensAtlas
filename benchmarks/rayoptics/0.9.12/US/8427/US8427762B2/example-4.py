"""US8427762B2/example-4: telephoto lens, 10 elements, 133.3 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 133.3 / 2.06
HALF_FIELD = 9.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.402, 10.56, (1.59282, 68.6)),  # 1
    (-1157.708, 0.15, None),
    (69.524, 5.89, (1.84666, 23.9)),
    (181.327, 1.78, None),
    (558.435, 3.5, (1.8, 29.8)),  # 5
    (32.649, 13.67, (1.55332, 71.7)),
    (310.611, 0.15, None),
    (25.606, 3.5, (1.51633, 64.1)),
    (23.843, 11.87, None),
    (0.0, 3.26, None),  # 10: stop
    (-387.775, 7.83, (1.84666, 23.9)),
    (-37.589, 2.0, (1.79952, 42.2)),
    (45.068, 21.84, None),
    (-55.751, 2.0, (1.7552, 27.5)),
    (73.482, 9.26, (1.804, 46.6)),  # 15
    (-55.518, 1.57, None),
    (83.836, 8.21, (1.883, 40.8)),
    (-1879.098, 51.86, None),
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
