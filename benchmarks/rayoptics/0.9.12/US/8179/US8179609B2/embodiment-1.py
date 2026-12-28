"""US8179609B2/embodiment-1: zoom lens, 22 elements, 7.8 to 170.68 mm, f/1.8 to 2.63. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d25, d42
    1: (7.8, 1.8, 35.19, 0.41, 61.23, 6.98, 2.17, 7.033586),
    2: (20.67, 1.8, 14.9, 27.98, 18.97, 15.28, 8.56, 7.033992),
    3: (170.68, 2.63, 1.85, 55.17, 11.88, 1.94, 1.79, 7.029215),
}


def rows(d11, d18, d21, d25, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-210.024, 2.3, (1.72047, 34.7)),  # 1
        (145.102, 4.91, None),
        (491.656, 2.2, (1.84666, 23.8)),
        (236.1, 8.88, (1.43875, 95)),
        (-196.805, 0.4, None),  # 5
        (152.079, 11.02, (1.43387, 95.1)),
        (-147.909, 6.94, None),
        (136.777, 7.72, (1.5924, 68.3)),
        (-441.404, 0.15, None),
        (62.631, 6.49, (1.72916, 54.7)),  # 10
        (131.205, d11, None),
        (72.053, 1.0, (1.883, 40.8)),
        (14.82, 6.2, None),
        (-45.643, 6.88, (1.80809, 22.8)),
        (-12.496, 0.75, (1.883, 40.8)),  # 15
        (94.745, 0.18, None),
        (30.451, 2.41, (1.6668, 33)),
        (82.062, d18, None),
        (-38.647, 0.75, (1.757, 47.8)),
        (60.193, 2.42, (1.84649, 23.9)),  # 20
        (-1560.081, d21, None),
        (-172.49, 3.22, (1.64, 60.1)),
        (-44.456, 0.15, None),
        (84.388, 3.66, (1.51633, 64.1)),
        (-130.776, d25, None),  # 25
        (0.0, 2.0, None),  # 26: stop
        (63.114, 6.26, (1.51742, 52.4)),
        (-38.329, 1.0, (1.834, 37.2)),
        (-187.721, 36.0, None),
        (-56.536, 2.41, (1.51633, 64.1)),  # 30
        (-35.722, 0.1, None),
        (-503.242, 0.8, (1.801, 35)),
        (30.789, 5.54, (1.50127, 56.5)),
        (-125.107, 0.15, None),
        (61.177, 5.93, (1.48749, 70.2)),  # 35
        (-36.075, 0.85, (1.883, 40.8)),
        (-84.336, 0.23, None),
        (53.704, 3.66, (1.51633, 64.1)),
        (-144.281, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 40
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, d42, None),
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
