"""US11520126B2/example-3: zoom lens, 17 elements, 31.489 to 43.168 mm, f/2.5 to 2.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 4000.0
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d13, d19, d37, d43
    1: (31.4887, 2.49826, 29.6087, 77.0039, 2.0, 16.5, 1.010344),
    2: (36.8333, 2.50535, None, 44.2524, 32.3352, 19.1162, 1.016207),
    3: (43.1684, 2.52409, None, 3.0, 54.4314, 24.5036, 0.997219),
}


def rows(d13, d19, d37, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.1821, 3.5, (1.80518, 25.5)),  # 1
        (49.7563, 8.9741, None),
        (99.6106, 10.5089, (1.738, 32.3)),
        (-424.4085, 0.2, None),
        (131.9608, 2.8, (1.48749, 70.2)),  # 5
        (46.5436, 10.4819, None),
        (-328.5134, 2.5, (1.497, 81.6)),
        (58.1735, 12.8111, None),
        (-50.1645, 2.5, (1.497, 81.6)),
        (140.7202, 8.5101, None),  # 10
        (148.3983, 14.1515, (1.59349, 67)),
        (-63.1343, 15.9163, None),
        (0.0, d13, None),
        (52.3712, 2.7844, (1.497, 81.6)),
        (64.2427, 4.6203, None),  # 15
        (155.4122, 2.2, (1.56732, 42.8)),
        (55.8105, 1.5867, None),
        (69.2849, 7.121, (1.497, 81.6)),
        (-190.1472, d19, None),
        (0.0, 2.7461, None),  # 20: stop
        (-66.5271, 2.0, (1.48749, 70.2)),
        (98.0538, 2.8326, None),
        (235.9159, 3.5305, (1.5927, 35.4)),
        (-147.2914, 12.0497, None),
        (0.0, 28.9314, None),  # 25
        (1909.9752, 5.8059, (1.5927, 35.4)),
        (-90.9241, 16.1331, None),
        (69.1594, 9.9988, (1.4586, 90.2)),
        (-154.3226, 0.8832, None),
        (-246.4103, 2.2, (1.83481, 42.7)),  # 30
        (63.0793, 3.4342, None),
        (133.4242, 10.2324, (1.437, 95.1)),
        (-63.9307, 0.9978, None),
        (-59.0237, 2.2, (1.738, 32.3)),
        (-126.262, 0.2, None),  # 35
        (86.4055, 10.9539, (1.4586, 90.2)),
        (-98.6313, d37, None),
        (0.0, 91.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
        (0.0, 1.0, (1.47401, 65.4)),  # 40
        (0.0, 1.0, None),
        (0.0, 3.0, (1.50847, 61.2)),
        (0.0, d43, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
    lens = build(table, focal / f_number, angle or 0.0, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
