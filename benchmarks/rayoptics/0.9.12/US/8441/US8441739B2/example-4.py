"""US8441739B2/example-4: camera lens, 20 elements, 71.23 mm, f/4.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.23 / 4.25
HALF_FIELD = 17.157

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (105.5853, 2.5, (1.83079, 33.24)),  # 1
    (61.8846, 8.8, (1.49782, 82.52)),
    (-2502.4443, 0.1, None),
    (61.0485, 8.5, (1.49782, 82.52)),
    (3247.119, 1.5, None),  # 5
    (1271.6072, 2.0, (1.81226, 39.72)),
    (32.2961, 6.622, None),
    (-72.5848, 1.8, (1.487588, 70.5)),
    (36.7994, 5.0132, (1.846586, 23.78)),
    (-408.4276, 2.4231, None),  # 10
    (-51.3707, 1.8, (1.729273, 54.64)),
    (460.3188, 22.173, None),
    (133.8896, 3.2225, (1.729405, 54.63)),
    (-138.3727, 0.1, None),
    (123.336, 2.0, (1.834, 37.16)),  # 15
    (39.9361, 5.9, (1.603001, 65.46)),
    (-99.243, 13.158, None),
    (-50.0, 2.0, (1.755199, 27.51)),
    (-69.2551, 17.641, None),
    (0.0, 0.1, None),  # 20: stop
    (53.4321, 3.7929, (1.716315, 55.44)),
    (-237.0413, 0.1, None),
    (41.6389, 4.0, (1.49782, 82.52)),
    (-6903.8689, 2.0, (1.849124, 31.49)),
    (44.4196, 16.778, None),  # 25
    (0.0, 2.0, None),
    (71.7392, 3.4, (1.80809, 22.79)),
    (-105.2565, 1.6, (1.692515, 55.47)),
    (34.4941, 2.6264, None),
    (-771.7031, 1.6, (1.840743, 30.47)),  # 30
    (64.2379, 1.5, None),
    (0.0, 1.5, None),
    (47.779, 4.1209, (1.51429, 65.99)),
    (-96.182, 0.1, None),
    (62.0757, 3.9, (1.504175, 66.58)),  # 35
    (-311.1825, 4.4088, None),
    (-33.3826, 1.9, (1.800999, 34.96)),
    (-53.0369, 51.785283, None),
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
