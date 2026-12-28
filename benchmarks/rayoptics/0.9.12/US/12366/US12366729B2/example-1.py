"""US12366729B2/example-1: telephoto lens, 19 elements, 392.005 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 392.005 / 2.9
HALF_FIELD = 3.13375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (500.0, 7.0, (1.5186, 69.89)),  # 1
    (50155.639, 0.3, None),
    (172.1985, 12.0, (1.433852, 95.25)),
    (559.2575, 119.077, None),
    (141.8474, 11.5, (1.433852, 95.25)),  # 5
    (-457.997, 2.1814, None),
    (-638.2538, 3.0, (1.68376, 37.64)),
    (269.5417, 21.6254, None),
    (103.5879, 8.0, (1.66382, 27.35)),
    (-5000.0, 1.5, None),  # 10
    (-571.5429, 3.0, (1.738, 32.26)),
    (65.7381, 7.0, (1.49782, 82.57)),
    (240.393, 19.5899, None),
    (76.6984, 7.25, (1.59349, 66.99)),
    (479.2851, 5.8959, None),  # 15
    (357.8302, 4.0, (1.95375, 32.33)),
    (45.0894, 7.5433, None),
    (0.0, 4.3913, None),  # 18: stop
    (-147.6061, 5.2382, (1.902, 25.26)),
    (-41.5553, 1.7, (1.7432, 49.26)),  # 20
    (336.5036, 2.0, None),
    (152.7003, 3.388, (1.755, 52.34)),
    (-1098.657, 0.3, None),
    (146.5231, 5.5, (1.64, 60.2)),
    (-105.8853, 1.5, (1.84666, 23.8)),  # 25
    (-264.8737, 2.0, None),
    (-269.8582, 1.7, (1.64, 60.2)),
    (199.0203, 43.8825, None),
    (0.0, 1.5, (1.5168, 64.14)),
    (0.0, 4.0, None),  # 30
    (140.9036, 11.8663, (1.78472, 25.64)),
    (-46.3311, 1.7, (1.94595, 17.98)),
    (-101.645, 1.2, None),
    (-391.2744, 4.193, (1.79504, 28.69)),
    (-97.7638, 15.2778, None),  # 35
    (-71.8729, 1.7, (2.001, 29.12)),
    (600.0, 54.5016, None),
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
