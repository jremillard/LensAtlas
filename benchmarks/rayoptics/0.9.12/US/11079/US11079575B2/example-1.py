"""US11079575B2/example-1: zoom lens, 22 elements, 71.5 to 196 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d25, d30, d41
    1: (71.5, 2.9, 11.2, 3.014, 50.598, 16.922, 1.903, 53.992451),
    2: (135.0, 2.9, None, 34.034, 19.577, 14.105, 4.72, 53.906191),
    3: (196.0, 2.9, None, 50.952, 2.66, 16.921, 1.903, 53.95363),
}


def rows(d5, d13, d25, d30, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (127.304, 2.8, (1.95, 29.37)),  # 1
        (89.338, 9.9, (1.49782, 82.57)),
        (-998.249, 0.1, None),
        (92.013, 7.7, (1.433852, 95.25)),
        (696.987, d5, None),  # 5
        (67.306, 2.4, (1.71999, 50.27)),
        (33.224, 10.25, None),
        (-131.888, 2.0, (1.618, 63.34)),
        (100.859, 2.0, None),
        (53.85, 4.4, (1.84666, 23.83)),  # 10
        (193.868, 3.55, None),
        (-73.371, 2.2, (1.603, 65.44)),
        (288.683, d13, None),
        (0.0, 2.5, None),  # 14: stop
        (581.555, 3.7, (1.83481, 42.73)),  # 15
        (-130.482, 0.2, None),
        (90.329, 3.85, (1.59319, 67.9)),
        (0.0, 0.2, None),
        (52.765, 4.9, (1.49782, 82.57)),
        (448.658, 2.043, None),  # 20
        (-118.745, 2.2, (2.001, 29.12)),
        (173.228, 4.55, None),
        (114.635, 5.75, (1.90265, 35.73)),
        (-66.799, 2.2, (1.58144, 40.98)),
        (41.996, d25, None),  # 25
        (57.835, 4.8, (1.49782, 82.57)),
        (-190.076, 0.1, None),
        (44.19, 2.0, (1.95, 29.37)),
        (28.478, 5.55, (1.59319, 67.9)),
        (166.406, d30, None),  # 30
        (52.698, 1.8, (1.804, 46.6)),
        (31.187, 5.15, None),
        (102.833, 3.35, (1.84666, 23.83)),
        (-102.758, 1.6, (1.71999, 50.27)),
        (42.059, 2.583, None),  # 35
        (0.0, 1.6, (1.95375, 32.33)),
        (68.581, 3.75, None),
        (101.229, 3.85, (1.59319, 67.9)),
        (-172.177, 0.15, None),
        (47.985, 3.9, (1.71999, 50.27)),  # 40
        (137.994, d41, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
