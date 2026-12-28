"""US11698517B2/table-4: zoom lens, 19 elements, 71.9 to 154.21 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d16, d22, d27, d31, d35, d37
    1: (71.9, 4.6, 17.2, 1e10, 5.299, 31.284, 18.383, 3.798, 23.069, 38.321, 1.001386),
    2: (135.0, 5.1, 9.0, 1e10, 43.825, 19.386, 19.553, 4.862, 22.005, 49.05, 1.002409),
    3: (291.36, 5.8, 4.2, 1e10, 74.329, 2.497, 23.815, 6.039, 20.828, 61.676, 1.008105),
    4: (67.02, 4.6, 17.3, 706.17, 5.299, 31.284, 18.383, 5.176, 21.692, 38.321, 0.998702),
    5: (110.68, 5.1, 9.2, 667.64, 43.825, 19.386, 19.553, 8.702, 18.165, 49.05, 0.99982),
    6: (154.21, 5.6, 4.4, 637.14, 74.329, 2.497, 23.815, 20.257, 6.61, 61.676, 1.002557),
}


def rows(d5, d16, d22, d27, d31, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (118.0, 4.4, (1.48749, 70.2)),  # 1
        (-21975.397, 0.2, None),
        (130.672, 1.95, (1.8044, 39.6)),
        (61.654, 7.7, (1.53775, 74.7)),
        (17419.442, d5, None),  # 5
        (-305.065, 0.96, (1.762, 40.1)),
        (29.167, 0.569, None),
        (29.456, 3.6, (1.65412, 39.7)),
        (161.556, 3.599, None),
        (0.0, 2.7, (1.5927, 35.3)),  # 10
        (-67.668, 3.405, None),
        (-109.802, 1.2, (1.7725, 49.6)),
        (26.122, 3.0, (1.80518, 25.4)),
        (89.182, 2.99, None),
        (-40.185, 1.2, (1.59522, 67.7)),  # 15
        (-210.247, d16, None),
        (0.0, 1.8, None),  # 17: stop
        (156.117, 3.5, (1.804, 46.5)),
        (-87.19, 0.2, None),
        (38.38, 6.2, (1.497, 81.6)),  # 20
        (-49.698, 1.2, (2.001, 29.1)),
        (-1480.388, d22, None),
        (62.249, 1.2, (2.001, 29.1)),
        (30.004, 5.7, (1.53775, 74.7)),
        (-146.839, 0.2, None),  # 25
        (66.574, 3.2, (1.95375, 32.3)),
        (1994.267, d27, None),
        (960.353, 2.13, (1.84666, 23.8)),
        (-54.671, 2.677, None),
        (-45.887, 0.8, (1.757, 47.8)),  # 30
        (31.355, d31, None),
        (-26.907, 1.3, (1.834, 37.2)),
        (-47.676, 0.2, None),
        (87.528, 3.4, (1.58913, 61.2)),
        (-95.902, d35, None),  # 35
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d37, None),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
