"""US11513325B2/example-9: zoom lens, 19 elements, 87.424 to 165.267 mm, f/2.49 to 2.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 12000.0
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d18, d39, d45
    1: (87.4243, 2.48662, 11.3591, 2.0, 49.3474, 16.5087, 1.023234),
    2: (120.1521, 2.49963, None, 21.7998, 23.4544, 22.6019, 1.014277),
    3: (165.2674, 2.50137, None, 42.6112, 2.0, 23.245, 1.013552),
}


def rows(d8, d18, d39, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (158.6413, 10.0175, (1.497, 81.6)),  # 1
        (-273.8412, 0.2, None),
        (311.4963, 3.5326, (1.72916, 54.7)),
        (892.256, 3.3464, None),
        (-338.4911, 3.0, (1.5927, 35.4)),  # 5
        (89.9289, 1.0408, None),
        (93.7905, 7.313, (1.8042, 46.5)),
        (413.4332, d8, None),
        (132.0442, 4.8128, (1.738, 32.3)),
        (116030.5108, 8.1492, None),  # 10
        (261.4, 2.0, (1.5168, 64.2)),
        (74.5854, 4.4387, None),
        (-155.9, 2.0, (1.5168, 64.2)),
        (52.1322, 6.502, None),
        (-69.5287, 2.0, (1.5168, 64.2)),  # 15
        (280.9188, 9.84, None),
        (140.9568, 3.5589, (1.673, 38.3)),
        (2177.0494, d18, None),
        (0.0, 17.7162, None),  # 19: stop
        (182.5469, 6.9361, (1.497, 81.6)),  # 20
        (-95.2408, 1.7296, None),
        (-70.1676, 2.2, (1.673, 38.3)),
        (-145.58, 3.7961, None),
        (82.3858, 7.5186, (1.5927, 35.4)),
        (-367.6821, 6.9237, None),  # 25
        (-185.0059, 2.2, (1.673, 38.3)),
        (87.047, 0.8957, None),
        (98.3063, 9.6956, (1.4586, 90.2)),
        (-85.4943, 31.4417, None),
        (57.9055, 2.2, (1.738, 32.3)),  # 30
        (52.404, 12.7743, None),
        (-50.0388, 2.2, (1.58144, 40.7)),
        (156.3203, 3.9223, None),
        (-562.0313, 5.1125, (1.738, 32.3)),
        (-109.1371, 0.2, None),  # 35
        (165.5609, 9.7787, (1.4586, 90.2)),
        (-92.3372, 0.2, None),
        (90.647, 8.6852, (1.4586, 90.2)),
        (-479.2008, d39, None),
        (0.0, 91.0, (1.5168, 64.2)),  # 40
        (0.0, 1.0, None),
        (0.0, 1.0, (1.47401, 65.4)),
        (0.0, 1.0, None),
        (0.0, 3.0, (1.50847, 61.2)),
        (0.0, d45, None),  # 45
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
