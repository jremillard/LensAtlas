"""US9519124B2/example-5: telephoto lens, 13 elements, 294.001 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 294.001 / 4.08
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (129.538, 6.0, (1.48749, 70.23)),  # 1
    (817.24, 6.518, None),
    (57.205, 13.0, (1.497, 81.54)),
    (257.405, 1.283, None),
    (221.569, 2.0, (1.883, 40.76)),  # 5
    (121.524, 22.702, None),
    (65.565, 1.31, (1.7725, 49.6)),
    (34.985, 10.5, (1.43875, 94.93)),
    (4028.723, 16.955, None),
    (0.0, 4.0, None),  # 10: stop
    (-95.863, 4.9, (1.74077, 27.79)),
    (-46.063, 2.2, (1.883, 40.76)),
    (-474.622, 19.286, None),
    (85.349, 1.5, (1.6779, 50.72)),
    (39.644, 5.5, (1.51633, 64.14)),  # 15
    (-367.055, 3.0, None),
    (194.797, 2.979, (1.80518, 25.42)),
    (3169.526, 2.5, (1.72916, 54.68)),
    (31.18, 30.963, None),
    (-136.382, 6.0, (1.84666, 23.78)),  # 20
    (-23.343, 2.5, (1.8081, 22.76)),
    (-67.243, 42.471156, None),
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
