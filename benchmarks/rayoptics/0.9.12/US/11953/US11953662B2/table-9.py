"""US11953662B2/table-9: zoom lens, 19 elements, 72.08 to 166.07 mm, f/4.6 to 6.1. RayOptics
0.9.12.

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
    1: (72.08, 4.6, 17.1, 1e10, 3.949, 22.031, 18.383, 3.798, 30.538, 39.195, 1.000891),
    2: (135.0, 5.2, 9.1, 1e10, 37.117, 10.806, 13.996, 7.525, 26.812, 54.807, 0.998578),
    3: (291.36, 5.8, 4.2, 1e10, 73.015, 1.523, 7.001, 6.039, 28.297, 71.085, 1.00345),
    4: (67.98, 4.6, 16.9, 709.5, 3.949, 22.031, 18.383, 5.027, 29.309, 39.195, 1.000516),
    5: (113.67, 5.2, 8.9, 676.2, 37.117, 10.806, 13.996, 11.016, 23.321, 54.807, 0.999119),
    6: (166.07, 6.1, 4.2, 640.2, 73.015, 1.523, 7.001, 18.376, 15.96, 71.085, 1.004636),
}


def rows(d5, d16, d22, d27, d31, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.587, 5.4, (1.48749, 70.2)),  # 1
        (452.199, 0.2, None),
        (93.385, 1.95, (1.834, 37.2)),
        (55.168, 7.7, (1.497, 81.6)),
        (874.413, d5, None),  # 5
        (-358.557, 0.96, (1.76385, 48.5)),
        (29.403, 0.569, None),
        (29.784, 3.2, (1.72047, 34.7)),
        (62.507, 2.704, None),
        (0.0, 2.7, (1.5927, 35.3)),  # 10
        (-54.422, 1.39, None),
        (-93.7, 1.2, (1.6968, 55.5)),
        (27.58, 3.0, (1.74, 28.3)),
        (79.006, 3.99, None),
        (-30.492, 1.2, (1.59282, 68.6)),  # 15
        (-124.524, d16, None),
        (0.0, 1.8, None),  # 17: stop
        (137.036, 4.634, (1.804, 46.5)),
        (-57.504, 0.2, None),
        (45.053, 6.2, (1.497, 81.6)),  # 20
        (-42.997, 1.2, (2.001, 29.1)),
        (-1140.563, d22, None),
        (61.508, 1.2, (2.001, 29.1)),
        (31.921, 5.7, (1.53775, 74.7)),
        (-211.767, 0.2, None),  # 25
        (55.543, 3.2, (1.881, 40.1)),
        (1762.466, d27, None),
        (-7660.58, 2.13, (1.84666, 23.8)),
        (-56.886, 1.98, None),
        (-55.474, 0.8, (1.7725, 49.6)),  # 30
        (30.574, d31, None),
        (-28.295, 1.3, (1.61272, 58.7)),
        (-43.3, 0.2, None),
        (93.405, 3.4, (1.48749, 70.2)),
        (-111.183, d35, None),  # 35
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
