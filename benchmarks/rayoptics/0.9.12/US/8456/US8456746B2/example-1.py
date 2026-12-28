"""US8456746B2/example-1: zoom lens, 19 elements, 8.5 to 144.5 mm, f/2 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d15, d18
    1: (8.5, 2.0, 32.91, 0.75, 57.4, 5.35),
    2: (144.5, 2.43, 2.18, 55.12, 5.68, 2.7),
}


def rows(d8, d15, d18):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1215.866, 2.2, (1.84666, 23.8)),  # 1
        (108.711, 6.0, None),
        (142.326, 11.66, (1.48749, 70.2)),
        (-195.338, 7.29, None),
        (120.29, 9.64, (1.58913, 61.1)),  # 5
        (-239.49, 0.15, None),
        (59.619, 6.41, (1.72916, 54.7)),
        (131.851, d8, None),
        (181.14, 0.75, (1.883, 40.8)),
        (15.297, 4.97, None),  # 10
        (-126.442, 5.34, (1.80809, 22.8)),
        (-15.029, 0.7, (1.883, 40.8)),
        (71.177, 0.14, None),
        (25.438, 3.12, (1.69895, 30.1)),
        (56.384, d15, None),  # 15
        (-30.12, 1.7, (1.8061, 40.9)),
        (35.77, 3.25, (1.84666, 23.8)),
        (-12743.994, d18, None),
        (0.0, 3.03, None),  # 19: stop
        (-403.202, 4.87, (1.62041, 60.3)),  # 20
        (-37.945, 0.19, None),
        (53.552, 7.91, (1.48749, 70.2)),
        (-28.176, 2.5, (1.883, 40.8)),
        (-54.394, 36.5, None),
        (-80.496, 5.32, (1.62588, 35.7)),  # 25
        (-33.779, 3.0, None),
        (716.64, 7.38, (1.51742, 52.4)),
        (-24.244, 1.2, (1.883, 40.8)),
        (-92.033, 1.1, None),
        (41.242, 6.97, (1.497, 81.5)),  # 30
        (-30.402, 1.2, (1.883, 40.8)),
        (72.269, 0.48, None),
        (43.485, 6.2, (1.497, 81.5)),
        (-38.534, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 35
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 6.78, None),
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
