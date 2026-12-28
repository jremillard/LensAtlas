"""US8976458B2/embodiment-5: telephoto lens, 17 elements, 146.215 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 146.215 / 2.91
HALF_FIELD = 4.198

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.7438, 3.8863, (1.92286, 20.9)),  # 1
    (124.6093, 11.9408, None),
    (63.7149, 4.6431, (1.437, 95.1)),
    (240.3845, 0.2, None),
    (45.638, 6.1479, (1.59349, 67)),  # 5
    (770.6956, 1.6, (1.90366, 31.3)),
    (66.9179, 4.1947, None),
    (35.0, 1.9473, (1.497, 81.6)),
    (40.0, 0.2, None),
    (36.78, 1.3, (2.001, 29.1)),  # 10
    (22.147, 6.9627, (1.437, 95.1)),
    (145.6278, 2.0, None),
    (115.9077, 1.05, (1.62041, 60.3)),
    (38.0267, 12.4586, None),
    (0.0, 2.0, None),  # 15: stop
    (84.6726, 3.2718, (1.7725, 49.6)),
    (-28.8255, 1.0, (1.74077, 27.8)),
    (21.9249, 2.6113, None),
    (35.519, 2.5607, (1.883, 40.8)),
    (-139.2717, 2.338, None),  # 20
    (-51.7022, 1.2, (1.92286, 20.9)),
    (16.766, 6.8309, (1.84666, 23.8)),
    (-20.1465, 0.8, (1.8042, 46.5)),
    (49.9259, 10.7942, None),
    (-890.0974, 2.7633, (1.84666, 23.8)),  # 25
    (-28.0037, 1.0, (1.5168, 64.2)),
    (-63.9542, 6.9924, None),
    (-24.8863, 1.2323, (1.5168, 64.2)),
    (-21.2838, 32.6144, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
