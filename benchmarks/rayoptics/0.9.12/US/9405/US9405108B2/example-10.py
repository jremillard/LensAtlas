"""US9405108B2/example-10: camera lens, 14 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 24.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.0248, 2.292, (1.7725, 49.6)),  # 1
    (-224.496, 0.81, None),
    (27.1867, 0.884, (1.72916, 54.68)),
    (12.9092, 3.868, None),
    (-24.9555, 0.851, (1.84666, 23.78)),  # 5
    (33.2739, 6.805, None),
    (-18.0197, 0.871, (1.618, 63.33)),
    (198.0251, 3.273, (1.62004, 36.26)),
    (-16.3825, 11.435, None),
    (54.5372, 2.145, (1.834, 37.16)),  # 10
    (-54.5372, 0.858, None),
    (-35.5941, 1.986, (1.51633, 64.14)),
    (-98.9794, 26.664, None),
    (30.3174, 2.34, (1.497, 81.54)),
    (-55.7848, 0.194, None),  # 15
    (0.0, 4.642, None),  # 16: stop
    (-34.6819, 0.595, (1.51742, 52.43)),
    (14.9128, 0.616, None),
    (90.352, 2.725, (1.48749, 70.23)),
    (-8.1243, 0.277, None),  # 20
    (-7.6801, 1.196, (1.804, 46.57)),
    (28.1539, 3.835, (1.497, 81.54)),
    (-19.0052, 0.2, None),
    (125.33, 4.457, (1.497, 81.54)),
    (-12.7151, 0.472, None),  # 25
    (31.7787, 2.138, (1.497, 81.54)),
    (-70.6195, 7.153, None),
    (0.0, 27.804, (1.51633, 64.14)),
    (0.0, 1.192, (1.50847, 61.19)),
    (0.0, 0.001961, None),  # 30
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
