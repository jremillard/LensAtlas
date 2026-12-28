"""US12399345B2/example-5: zoom lens, 29 elements, 144.48 to 411 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d30, d33
    1: (144.48, 4.1, 8.52, 2.5, 8.29, 80.94, 5.35, 23.06),
    2: (252.27, 4.1, 4.9, 47.55, 7.57, 36.61, 9.01, 19.4),
    3: (411.0, 4.1, 3.01, 82.95, 7.0, 1.78, 3.0, 25.41),
}


def rows(d5, d12, d14, d30, d33):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (176.924, 10.23, (1.497, 81.5)),  # 1
        (7195.119, 0.5, None),
        (149.004, 4.0, (1.673, 38.3)),
        (87.741, 15.84, (1.43875, 94.7)),
        (824.823, d5, None),  # 5
        (104.15, 8.25, (1.65412, 39.7)),
        (-292.447, 0.3, None),
        (-409.815, 1.8, (1.57501, 41.5)),
        (42.899, 9.13, None),
        (-512.719, 1.8, (1.497, 81.5)),  # 10
        (44.775, 7.48, (1.91082, 35.3)),
        (146.745, d12, None),
        (-75.055, 1.8, (1.72916, 54.7)),
        (-13401.153, d14, None),
        (190.237, 5.48, (1.59282, 68.6)),  # 15
        (-168.072, 0.3, None),
        (90.59, 4.76, (1.497, 81.5)),
        (501.29, 3.49, None),
        (-112.677, 2.2, (1.6516, 58.5)),
        (547.372, 4.41, None),  # 20
        (0.0, 14.16, None),  # 21: stop
        (90.213, 7.45, (1.59522, 67.7)),
        (-174.714, 7.47, None),
        (-357.946, 2.0, (1.6134, 44.3)),
        (61.677, 5.34, None),  # 25
        (195.369, 1.8, (1.85478, 24.8)),
        (62.924, 7.38, (1.59282, 68.6)),
        (-166.832, 0.15, None),
        (71.433, 5.02, (1.8707, 40.7)),
        (1004.073, d30, None),  # 30
        (-2872.035, 3.64, (1.89286, 20.4)),
        (-118.966, 1.5, (1.673, 38.3)),
        (58.892, d33, None),
        (24.066, 6.51, (1.53775, 74.7)),
        (224.864, 0.2, None),  # 35
        (44.663, 1.2, (1.804, 46.5)),
        (19.939, 5.99, (1.6668, 33)),
        (186.989, 1.2, (1.91082, 35.3)),
        (34.88, 3.18, None),
        (549.501, 1.1, (2.001, 29.1)),  # 40
        (15.135, 11.47, (1.72047, 34.7)),
        (-16.271, 1.0, (1.76385, 48.5)),
        (33.659, 1.04, None),
        (32.473, 9.45, (1.59551, 39.2)),
        (-20.737, 1.2, (1.76385, 48.5)),  # 45
        (-238.845, 5.96, None),
        (67.037, 9.34, (1.673, 38.3)),
        (-170.544, 4.92, None),
        (-209.118, 2.0, (2.001, 29.1)),
        (171.944, 36.41, None),  # 50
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
