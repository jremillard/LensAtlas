"""US11698517B2/table-21: zoom lens, 20 elements, 103 to 187.6 mm, f/2.9 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d14, d16, d27, d30, d32, d38
    1: (103.0, 2.9, 11.9, 1e10, 1.528, 58.612, 1.0, 10.551, 41.491, 18.372, 1.000686),
    2: (200.0, 3.6, 6.0, 1e10, 28.745, 23.382, 9.012, 14.035, 50.628, 5.75, 1.002459),
    3: (292.0, 4.1, 4.1, 1e10, 41.231, 2.0, 17.908, 10.471, 57.873, 2.07, 1.000067),
    4: (96.53, 2.9, 11.9, 939.77, 1.528, 58.612, 1.0, 11.788, 34.07, 24.556, 1.000217),
    5: (158.13, 3.5, 6.3, 939.77, 28.745, 23.382, 9.012, 19.63, 26.324, 24.46, 0.999811),
    6: (187.6, 4.1, 4.4, 939.77, 41.231, 2.0, 17.908, 24.175, 14.824, 31.415, 1.000295),
}


def rows(d5, d14, d16, d27, d30, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (193.512, 2.4, (1.90366, 31.3)),  # 1
        (82.686, 10.18, (1.497, 81.6)),
        (-451.165, 0.2, None),
        (72.421, 8.78, (1.437, 95.1)),
        (549.259, d5, None),  # 5
        (141.133, 5.05, (1.85478, 24.8)),
        (-421.355, 2.134, None),
        (20392.485, 2.8, (1.57501, 41.5)),
        (66.706, 5.0, None),
        (-226.826, 1.6, (1.59349, 67)),  # 10
        (57.892, 3.5, (1.84666, 23.8)),
        (132.431, 4.735, None),
        (-68.309, 1.5, (1.58267, 46.5)),
        (116.51, d14, None),
        (131.781, 6.459, (1.741, 52.7)),  # 15
        (-83.245, d16, None),
        (78.287, 8.43, (1.437, 95.1)),
        (-56.31, 1.3, (1.72, 50.2)),
        (2545.556, 3.585, None),
        (0.0, 4.0, None),  # 20: stop
        (-143.686, 1.8, (1.7495, 35.3)),
        (125.656, 2.433, None),
        (102.485, 1.3, (1.85478, 24.8)),
        (43.003, 7.2, (1.6968, 55.5)),
        (-114.001, 0.2, None),  # 25
        (56.611, 3.576, (1.90043, 37.4)),
        (96.667, d27, None),
        (-236.335, 3.33, (1.84666, 23.8)),
        (-41.24, 0.8, (1.65412, 39.7)),
        (40.597, d30, None),  # 30
        (118.655, 4.642, (1.59349, 67)),
        (-105.336, d32, None),
        (-73.711, 1.5, (1.883, 40.8)),
        (155.486, 6.11, None),
        (85.318, 5.62, (1.72825, 28.5)),  # 35
        (-162.178, 16.011, None),
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d38, None),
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
