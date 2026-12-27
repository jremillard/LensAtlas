"""US11269164B2/example-4: zoom lens, 16 elements, 72.1 to 292 mm, f/4.68 to 6.19. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d13, d25, d29
    1: (72.1, 4.68, 16.89, 2.0, 30.0, 2.777, 64.995466),
    2: (100.0, 4.9, None, 22.956, 25.721, 2.495, 69.555123),
    3: (292.0, 6.19, None, 58.0, 2.0, 5.785, 89.980011),
}


def rows(d5, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (124.8083, 4.6, (1.48749, 70.32)),  # 1
        (0.0, 0.2, None),
        (111.5077, 1.8, (1.62004, 36.4)),
        (51.2894, 7.2, (1.497, 81.61)),
        (-4057.4569, d5, None),  # 5
        (1232.8716, 1.7, (1.6968, 55.52)),
        (32.6209, 3.624, None),
        (33.118, 5.224, (1.78472, 25.64)),
        (-126.9611, 1.768, None),
        (-243.64, 1.3, (1.7725, 49.62)),  # 10
        (37.7537, 4.3, None),
        (-33.1285, 1.2, (1.85026, 32.35)),
        (-124.4232, d13, None),
        (80.2408, 1.2, (1.801, 34.92)),
        (32.8582, 5.862, (1.64, 60.19)),  # 15
        (-70.914, 1.5, None),
        (40.5722, 6.0, (1.48749, 70.32)),
        (-43.0594, 1.3, (1.8061, 40.97)),
        (-2388.6437, 2.7, None),
        (0.0, 18.922, None),  # 20: stop
        (812.4602, 1.2, (1.834, 37.18)),
        (34.5376, 5.275, (1.5168, 63.88)),
        (-59.1982, 0.2, None),
        (75.5608, 3.209, (1.801, 34.92)),
        (-197.1038, d25, None),  # 25
        (-76.9453, 2.263, (1.80518, 25.45)),
        (-41.7537, 6.5, None),
        (-33.9973, 1.0, (1.7725, 49.62)),
        (132.3165, d29, None),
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
