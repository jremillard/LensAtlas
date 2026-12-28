"""US11150451B2/example-10: zoom lens, 16 elements, 51.25 to 243.75 mm, f/4.6 to 6.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d22, d26, d30
    1: (51.25, 4.6, 16.2, 1.5, 33.847, 20.245, 7.944, 14.315952),
    2: (150.0, 5.44, 5.5, 42.947, 12.518, 9.019, 19.17, 30.455233),
    3: (243.75, 6.4, 3.4, 53.964, 1.5, 2.0, 26.189, 45.812061),
}


def rows(d5, d11, d22, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.12588, 2.0, (1.6727, 32.2)),  # 1
        (54.8666, 4.428, (1.5168, 63.9)),
        (312.17775, 0.0, None),
        (101.16252, 3.952, (1.58913, 61.2)),
        (-323.20365, d5, None),  # 5
        (43.38347, 3.058, (1.84666, 23.8)),
        (-138.79221, 0.687, None),
        (-376.50943, 1.0, (1.8061, 41)),
        (28.98442, 2.791, None),
        (-34.24602, 1.0, (1.8061, 41)),  # 10
        (0.0, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (91.93396, 4.597, (1.618, 63.3)),
        (-20.7069, 1.0, (1.85026, 32.4)),
        (-85.24875, 0.0, None),  # 15
        (26.52497, 2.766, (1.83481, 42.7)),
        (53.58887, 9.298, None),
        (1031.0232, 1.0, (1.83481, 42.7)),
        (19.27465, 4.338, (1.49782, 82.6)),
        (-49.99316, 0.0, None),  # 20
        (71.99304, 2.412, (1.79504, 28.7)),
        (-115.55384, d22, None),
        (169183.09, 2.296, (1.72825, 28.4)),
        (-37.98446, 0.527, None),
        (-42.61955, 1.0, (1.83481, 42.7)),  # 25
        (61.50123, d26, None),
        (-19.99185, 1.0, (1.83481, 42.7)),
        (-44.54325, 0.0, None),
        (106.57684, 2.315, (1.84666, 23.8)),
        (-279.81339, d30, None),  # 30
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
