"""US8179609B2/embodiment-6: zoom lens, 23 elements, 10.5 to 389.75 mm, f/2 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d28, d45
    1: (10.5, 2.0, 27.65, 1.11, 128.18, 10.75, 14.29, 9.850169),
    2: (56.74, 2.0, 5.54, 87.62, 21.7, 27.82, 17.19, 9.858794),
    3: (389.75, 4.0, 0.81, 123.45, 9.43, 2.17, 19.28, 9.823318),
}


def rows(d10, d18, d21, d28, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19301.78, 3.0, (1.8061, 40.9)),  # 1
        (202.516, 0.88, None),
        (194.296, 13.71, (1.43387, 95.1)),
        (-243.941, 10.21, None),
        (188.011, 7.81, (1.43387, 95.1)),  # 5
        (1582.239, 0.2, None),
        (157.477, 7.02, (1.43387, 95.1)),
        (466.036, 0.2, None),
        (117.921, 7.91, (1.43387, 95.1)),
        (304.547, d10, None),  # 10
        (1604.466, 1.0, (1.883, 40.8)),
        (21.661, 7.46, None),
        (-51.352, 0.9, (1.816, 46.6)),
        (307.087, 0.7, None),
        (42.981, 5.33, (1.80809, 22.8)),  # 15
        (-91.985, 0.45, None),
        (-256.169, 1.1, (1.816, 46.6)),
        (102.422, d18, None),
        (-62.236, 1.3, (1.717, 47.9)),
        (69.568, 2.69, (1.84649, 23.9)),  # 20
        (462.652, d21, None),
        (1889.513, 5.28, (1.60738, 56.8)),
        (-54.718, 0.15, None),
        (50.333, 7.92, (1.51823, 58.9)),
        (-107.561, 0.35, None),  # 25
        (37.75, 9.01, (1.48749, 70.2)),
        (-67.3, 1.5, (1.834, 37.2)),
        (48.501, d28, None),
        (0.0, 1.0, None),  # 29: stop
        (704.545, 3.5, (1.48749, 70.2)),  # 30
        (-45.672, 1.5, (1.883, 40.8)),
        (151.874, 48.91, None),
        (-101.801, 5.47, (1.51742, 52.4)),
        (-38.679, 0.15, None),
        (537.796, 1.2, (1.7725, 49.6)),  # 35
        (129.74, 5.3, (1.51742, 52.4)),
        (-60.602, 0.4, None),
        (50.575, 7.42, (1.51742, 52.4)),
        (-40.018, 1.2, (1.883, 40.8)),
        (81.56, 0.15, None),  # 40
        (31.27, 5.9, (1.48749, 70.2)),
        (152.056, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, d45, None),  # 45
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
