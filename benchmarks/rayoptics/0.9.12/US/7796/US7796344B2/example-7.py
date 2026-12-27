"""US7796344B2/example-7: zoom lens, 14 elements, 41.202 to 194.16 mm, f/3.9 to 7.15. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22, d24, d26
    1: (41.2015, 3.90425, 15.9191, 2.5522, 38.324, 11.6995, 4.4053, 26.3749, 7.0, 1.031761),
    2: (89.3994, 4.07258, None, 38.3334, 19.3298, 14.2015, 9.3079, 18.5146, 10.0114, 0.948696),
    3: (194.16, 7.14509, None, 43.0238, 1.5, 5.0616, 12.2129, 3.0265, 65.5311, 0.972321),
}


def rows(d5, d11, d17, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.9758, 1.5, (1.878, 38.2)),  # 1
        (54.5842, 5.004, (1.5067, 70.5)),
        (1075.4113, 0.1936, None),
        (43.5144, 5.4092, (1.51728, 69.7)),
        (242.2934, d5, None),  # 5
        (-80.3278, 0.9, (1.7567, 36.3)),
        (24.3106, 2.818, (1.82114, 24.1)),
        (152.9876, 1.0, None),
        (-1049.553, 1.0, (1.7567, 36.3)),
        (24.1581, 2.3075, (1.84666, 23.8)),  # 10
        (59.6208, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (143.6378, 1.8888, (1.66547, 55.2)),
        (-74.5495, 0.2005, None),
        (44.8361, 3.2963, (1.5254, 70.5)),  # 15
        (-32.5743, 0.9, (1.84666, 23.9)),
        (-172.0539, d17, None),
        (52.1391, 2.3769, (1.7847, 26.1)),
        (-78.226, 0.9999, (1.82027, 29.7)),
        (37.6805, d20, None),  # 20
        (141.3574, 2.3749, (1.70154, 41.1)),
        (-51.3574, d22, None),
        (-46.7174, 0.7743, (1.497, 81.6)),
        (55.2261, d24, None),
        (0.0, 4.2, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
