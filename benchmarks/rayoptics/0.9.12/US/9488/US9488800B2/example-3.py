"""US9488800B2/example-3: wide-angle lens, 14 elements, 24.28 mm, f/4.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 24.28 / 4.95
HALF_FIELD = 52.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.0, 5.85, (1.7725, 49.6)),  # 1
    (87.985, 0.16, None),
    (30.776, 1.68, (1.95906, 17.5)),
    (15.91, 6.57, None),
    (38.462, 1.3, (1.883, 40.8)),  # 5
    (16.532, 3.66, None),
    (47.455, 1.2, (1.883, 40.8)),
    (25.794, 1.97, None),
    (100.003, 18.61, (1.60342, 38)),
    (-26.507, 0.16, None),  # 10
    (-51.626, 6.96, (1.7495, 35.3)),
    (20.0, 0.18, None),
    (23.064, 5.2, (2.00272, 19.3)),
    (-10.819, 1.0, (1.94595, 18)),
    (-131.867, 2.7, None),  # 15
    (0.0, 11.1, None),  # 16: stop
    (-213.193, 1.0, (1.804, 46.6)),
    (66.347, 0.16, None),
    (25.041, 4.5, (1.58144, 40.7)),
    (-50.688, 0.2, None),  # 20
    (202.058, 1.13, (2.00069, 25.5)),
    (17.599, 13.44, (1.497, 81.6)),
    (-14.521, 1.25, (1.883, 40.8)),
    (-30.441, 0.16, None),
    (-86.737, 6.54, (1.618, 63.4)),  # 25
    (-25.346, 57.0, None),
    (0.0, 1.74, (1.5168, 64.2)),
    (0.0, 2.899819, None),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
