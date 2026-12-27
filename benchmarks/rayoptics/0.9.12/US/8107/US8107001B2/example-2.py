"""US8107001B2/example-2: zoom lens, 14 elements, 32.68 to 150.38 mm, f/3.39 to 4.21. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d13, d19, d25, d27
    1: (32.68, 3.39, 20.205, 1.19, 29.87, 14.67, 40.53, 0.52),
    2: (77.68, 3.79, None, 22.72, 15.21, 13.89, 51.54, 0.47),
    3: (150.38, 4.21, None, 32.28, 2.0, 15.69, 60.1, 0.5),
}


def rows(d6, d13, d19, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.42, 5.72, (1.48749, 70.23)),  # 1
        (0.0, 0.05, None),
        (54.156, 1.8, (1.7552, 27.53)),
        (29.434, 1.5, (1.63387, 23.38)),
        (33.569, 8.99, (1.48749, 70.23)),  # 5
        (1728.235, d6, None),
        (-71.336, 0.99, (1.57135, 52.95)),
        (20.058, 3.38, None),
        (-37.416, 1.5, (1.48749, 70.23)),
        (21.53, 3.72, (1.80518, 25.46)),  # 10
        (0.0, 0.95, None),
        (-59.647, 1.19, (1.8061, 33.27)),
        (583.809, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (60.888, 2.32, (1.755, 52.32)),  # 15
        (-226.953, 0.01, None),
        (28.226, 5.6739, (1.48749, 70.23)),
        (-41.749, 2.0, (1.80518, 25.46)),
        (-2329.704, d19, None),
        (42.094, 3.0, (1.72342, 37.99)),  # 20
        (18.874, 2.42, None),
        (-466.692, 3.0, (1.48749, 70.44)),
        (-65.602, 0.88, None),
        (23.286, 5.56, (1.53172, 48.84)),
        (162.961, d25, None),  # 25
        (0.0, 4.57, (1.5168, 64.2)),
        (0.0, d27, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
