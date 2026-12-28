"""US11520126B2/example-2: zoom lens, 16 elements, 23.687 to 31.488 mm, f/2.5 to 2.51. RayOptics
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
    1: (23.687, 2.49745, 37.0165, 94.8714, 2.0, 16.6813, 1.00119),
    2: (27.2972, 2.49787, None, 58.1709, 37.152, 18.4297, 1.00908),
    3: (31.4875, 2.50641, None, 12.084, 62.4864, 22.0302, 1.00223),
}


def rows(d13, d17, d35, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.9772, 4.5, (1.8081, 22.8)),  # 1
        (56.9989, 15.6277, None),
        (130.8435, 11.6511, (1.84666, 23.8)),
        (-1179.5749, 0.2, None),
        (100.0232, 3.0, (1.72916, 54.7)),  # 5
        (49.0034, 12.5416, None),
        (440.2276, 2.8, (1.55032, 75.5)),
        (59.0778, 17.6251, None),
        (-59.1453, 2.5, (1.497, 81.6)),
        (128.3144, 13.3701, None),  # 10
        (171.2172, 20.7145, (1.48749, 70.2)),
        (-60.6755, 46.9698, None),
        (0.0, d13, None),
        (231.6421, 2.2, (1.58144, 40.7)),
        (82.5884, 0.2, None),  # 15
        (81.6513, 7.4883, (1.497, 81.6)),
        (-196.2843, d17, None),
        (0.0, 2.4828, None),  # 18: stop
        (-80.8016, 2.0, (1.48749, 70.2)),
        (87.3997, 2.3783, None),  # 20
        (120.0749, 3.6186, (1.5927, 35.4)),
        (-190.2673, 30.2129, None),
        (0.0, 29.9841, None),
        (808.6389, 5.6812, (1.5927, 35.4)),
        (-112.9964, 7.0826, None),  # 25
        (77.5226, 10.1003, (1.4586, 90.2)),
        (-153.1811, 1.046, None),
        (-211.5805, 2.2, (1.83481, 42.7)),
        (65.4379, 2.5421, None),
        (98.5969, 11.6894, (1.437, 95.1)),  # 30
        (-71.3655, 1.5601, None),
        (-60.824, 2.2, (1.738, 32.3)),
        (-130.2959, 0.2, None),
        (99.9653, 11.8806, (1.4586, 90.2)),
        (-92.1718, d35, None),  # 35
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
