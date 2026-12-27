"""US7924510B2/example-4: camera lens, 6 elements, 5.74 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.74 / 1.5
HALF_FIELD = 27.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-32.004, 0.6778, (1.7725, 49.6)),  # 1
    (7.0336, 3.71577, None),
    (167.3698, 1.73127, (1.801, 35)),
    (-14.7816, 0.25329, None),
    (6.6514, 3.1188, (1.755, 52.3)),  # 5
    (-42.5582, 1.56177, None),
    (0.0, 0.51367, None),  # 7: stop
    (-7.6177, 0.60001, (1.92286, 18.9)),
    (7.6177, 0.51364, None),
    (0.0, 2.59001, (1.83481, 42.7)),  # 10
    (-7.374, 0.1, None),
    (8.1528, 2.5803, (1.755, 52.3)),
    (-57.4927, 5.222242, None),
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
