"""US11092790B2/example-3: telephoto lens, 8 elements, 48.436 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 48.436 / 2.4
HALF_FIELD = 10.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.922, 4.6, (1.83481, 42.73)),  # 1
    (44.82386, 0.45, None),
    (18.87661, 6.96, (1.618, 63.4)),
    (-35.783, 1.0, (1.60342, 38.01)),
    (11.32301, 5.82, None),  # 5
    (0.0, 8.62, None),  # 6: stop
    (-10.83681, 3.75, (1.59551, 39.23)),
    (59.352, 4.46, (1.618, 63.4)),
    (-17.0153, 0.2, None),
    (0.0, 3.03, (1.85026, 32.27)),  # 10
    (-54.11358, 4.57, None),
    (352.20715, 4.69, (1.497, 81.59)),
    (-19.122, 1.0, (1.54814, 45.83)),
    (-37.04692, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 15
    (0.0, 10.542, None),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
