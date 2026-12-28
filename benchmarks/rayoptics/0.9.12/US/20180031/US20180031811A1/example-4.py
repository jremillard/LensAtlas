"""US20180031811A1/example-4: telephoto lens, 17 elements, 587.8 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 587.8 / 4.08
HALF_FIELD = 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1200.5127, 5.0, (1.5168, 63.88)),  # 1
    (1199.6476, 1.0, None),
    (225, 16.4, (1.43385, 95.25)),
    (-1939.6468, 80.0, None),
    (161.4252, 16.6, (1.43385, 95.25)),  # 5
    (-625.3189, 2.15, None),
    (-566.2858, 6.0, (1.61266, 44.46)),
    (350.3515, 104.8, None),
    (70.3762, 3.5, (1.7725, 49.62)),
    (47.5154, 10.8, (1.49782, 82.57)),  # 10
    (243.3331, 17.545, None),
    (0.0, 3.0, (1.92286, 20.88)),
    (-206.782, 2.5, (1.83481, 42.73)),
    (82.7523, 45.385, None),
    (0.0, 13.2, None),  # 15: stop
    (125.8462, 1.8, (1.90265, 35.73)),
    (46.604, 6.0, (1.59319, 67.9)),
    (-146.6583, 10.0, None),
    (-252.0989, 3.2, (1.78472, 25.72)),
    (-68.001, 2.0, (1.49782, 82.57)),  # 20
    (67.9727, 1.7, None),
    (0.0, 1.8, (1.816, 46.59)),
    (75.4444, 4.5, None),
    (46.959, 7.4, (1.61266, 44.46)),
    (-46.959, 1.15, None),  # 25
    (-46.224, 1.7, (1.92286, 20.88)),
    (-75.1558, 7.4, None),
    (-59.2874, 2.45, (1.59319, 67.9)),
    (42.619, 1.95, None),
    (51.7215, 5.4, (1.67003, 47.14)),  # 30
    (-154.5582, 6.15, None),
    (0.0, 1.5, (1.5168, 63.88)),
    (0.0, 75.12, None),
]


def build(angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(HALF_FIELD)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
