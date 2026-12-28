"""US11513325B2/example-2: zoom lens, 16 elements, 23.687 to 31.487 mm, f/2.5 to 2.51. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d13, d17, d35, d41
    1: (23.6871, 2.49959, 37.0162, 94.8321, 2.0, 16.6111, 1.00131),
    2: (27.2973, 2.50085, None, 58.1504, 37.1341, 18.3587, 1.0092),
    3: (31.4874, 2.50838, None, 12.0921, 62.4686, 21.9582, 1.00238),
}


def rows(d13, d17, d35, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.8319, 4.5, (1.8081, 22.8)),  # 1
        (57.0004, 15.6728, None),
        (131.4531, 11.6189, (1.84666, 23.8)),
        (-1168.1299, 0.2, None),
        (99.6654, 3.0, (1.72916, 54.7)),  # 5
        (49.0299, 12.5432, None),
        (443.0048, 2.8, (1.55032, 75.5)),
        (58.9824, 17.6327, None),
        (-59.1546, 2.5, (1.497, 81.6)),
        (128.2744, 13.3703, None),  # 10
        (171.1404, 20.7047, (1.48749, 70.2)),
        (-60.6769, 46.9739, None),
        (0.0, d13, None),
        (231.5672, 2.2, (1.58144, 40.7)),
        (82.5734, 0.2, None),  # 15
        (81.6331, 7.4888, (1.497, 81.6)),
        (-196.1965, d17, None),
        (0.0, 2.4822, None),  # 18: stop
        (-80.8311, 2.0, (1.48749, 70.2)),
        (87.3754, 2.3827, None),  # 20
        (120.3688, 3.6162, (1.5927, 35.4)),
        (-189.7762, 30.2202, None),
        (0.0, 29.9914, None),
        (837.2777, 5.6728, (1.5927, 35.4)),
        (-112.7594, 7.1869, None),  # 25
        (77.2582, 10.1338, (1.4586, 90.2)),
        (-153.0545, 1.0237, None),
        (-213.7415, 2.2, (1.83481, 42.7)),
        (65.3217, 2.5374, None),
        (98.1732, 11.6897, (1.437, 95.1)),  # 30
        (-71.594, 1.5633, None),
        (-60.9547, 2.2, (1.738, 32.3)),
        (-130.9828, 0.2, None),
        (99.8837, 11.8512, (1.4586, 90.2)),
        (-92.5572, d35, None),  # 35
        (0.0, 91.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
        (0.0, 1.0, (1.47401, 65.4)),
        (0.0, 1.0, None),
        (0.0, 3.0, (1.50847, 61.2)),  # 40
        (0.0, d41, None),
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
