"""US10338360B2/table-22: zoom lens, 14 elements, 56.5 to 291.183 mm, f/4.6 to 6.58. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26
    1: (56.5, 4.6, 14.5, 6.36, 35.327, 15.053, 3.182, 51.995873),
    2: (121.921, 5.58, 6.6, 45.954, 20.675, 13.327, 3.572, 67.98569),
    3: (291.183, 6.58, 2.7, 77.877, 3.0, 17.0505, 3.3, 82.221241),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.185, 5.94, (1.51633, 64.14)),  # 1
        (1830.88, 0.15, None),
        (115.982, 1.7, (1.7859, 44.2)),
        (40.698, 8.27, (1.48749, 70.24)),
        (518.618, d5, None),  # 5
        (-258.147, 1.2, (1.79952, 42.2)),
        (18.696, 2.96, (1.84666, 23.78)),
        (66.301, 2.101, None),
        (-43.026, 1.1, (1.804, 46.58)),
        (-1304.849, d10, None),  # 10
        (84.443, 3.22, (1.72916, 54.68)),
        (-105.929, 0.2, None),
        (29.495, 4.92, (1.497, 81.55)),
        (-62.708, 1.2, (1.8061, 33.27)),
        (95.293, 2.7, None),  # 15
        (0.0, d16, None),  # 16: stop
        (94.317, 1.1, (1.8061, 33.27)),
        (28.435, 1.242, None),
        (59.789, 4.54, (1.58913, 61.13)),
        (-57.035, 0.2, None),  # 20
        (23.908, 3.73, (1.58313, 59.37)),
        (146.952, d22, None),
        (-174.932, 2.11, (1.78472, 25.68)),
        (-43.449, 1.978, None),
        (-39.978, 1.0, (1.6968, 55.53)),  # 25
        (32.076, d26, None),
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
