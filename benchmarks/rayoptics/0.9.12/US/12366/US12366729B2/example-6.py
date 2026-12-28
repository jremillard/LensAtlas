"""US12366729B2/example-6: telephoto lens, 18 elements, 390 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 390 / 2.9
HALF_FIELD = 3.1505

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (414.8764, 8.7, (1.5186, 69.89)),  # 1
    (102533.89, 0.1, None),
    (217.095, 12.0, (1.433852, 95.25)),
    (1386.6916, 104.7213, None),
    (139.4073, 11.5, (1.433852, 95.25)),  # 5
    (-424.7939, 1.8871, None),
    (-416.7878, 3.0, (1.68376, 37.64)),
    (218.3903, 60.0262, None),
    (95.8113, 6.6, (1.66382, 27.35)),
    (-2146.8008, 0.1, None),  # 10
    (-1472.0872, 1.8, (1.737999, 32.26)),
    (53.2664, 8.8, (1.49782, 82.57)),
    (-1111.1147, 0.2, None),
    (66.4966, 6.5, (1.49782, 82.57)),
    (592.845, 4.5084, None),  # 15
    (659.6101, 3.5, (1.75575, 24.71)),
    (-8880.2436, 1.8, (1.804, 46.6)),
    (50.2599, 18.7153, None),
    (0.0, 7.521, None),  # 19: stop
    (-203.9986, 1.8, (1.910822, 35.25)),  # 20
    (133.9496, 3.3656, None),
    (-83.0862, 4.1, (1.846663, 23.78)),
    (-41.3019, 1.8, (1.49782, 82.57)),
    (219.2608, 4.6, None),
    (72.9679, 3.8, (1.654115, 39.68)),  # 25
    (730.7596, 37.1979, None),
    (58.5088, 5.5, (1.6968, 55.52)),
    (-497.4874, 10.0, None),
    (0.0, 1.5, (1.5168, 63.88)),
    (0.0, 0.1, None),  # 30
    (66.4007, 1.5, (1.804, 46.6)),
    (27.7295, 8.8, (1.61266, 44.46)),
    (-249.5278, 4.0868, None),
    (-68.1638, 1.5, (2.000694, 25.46)),
    (245.2521, 53.9997, None),  # 35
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
