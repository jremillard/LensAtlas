"""US10338360B2/table-10: zoom lens, 16 elements, 56.487 to 289.281 mm, f/4.12 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d13, d25, d29
    1: (56.487, 4.12, 14.5, 2.392, 37.25, 3.01, 52.030444),
    2: (100.026, 4.3, 8.0, 38.962, 20.522, 6.957, 51.135002),
    3: (289.281, 5.75, 2.8, 86.683, 3.0, 3.302, 67.830885),
}


def rows(d7, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.731, 5.94, (1.51633, 64.14)),  # 1
        (835.644, 0.2, None),
        (93.441, 5.9, (1.497, 81.55)),
        (264.691, 0.834, None),
        (231.354, 1.7, (1.7859, 44.2)),  # 5
        (52.84, 8.27, (1.48749, 70.24)),
        (557.551, d7, None),
        (511.658, 1.2, (1.7725, 49.6)),
        (19.983, 2.96, (1.84666, 23.78)),
        (50.884, 3.0, None),  # 10
        (-51.918, 2.9, (1.80518, 25.43)),
        (-24.951, 1.1, (1.9165, 31.6)),
        (-1369.725, d13, None),
        (89.562, 3.22, (1.72916, 54.68)),
        (-92.318, 0.2, None),  # 15
        (31.986, 4.92, (1.497, 81.55)),
        (-55.705, 1.2, (1.8061, 33.27)),
        (110.26, 2.7, None),
        (0.0, 15.0, None),  # 19: stop
        (77.37, 1.1, (1.85026, 32.27)),  # 20
        (30.463, 1.242, None),
        (64.484, 4.54, (1.58913, 61.13)),
        (-75.203, 0.2, None),
        (26.635, 3.73, (1.58313, 59.37)),
        (2317.443, d25, None),  # 25
        (-169.009, 2.11, (1.78472, 25.68)),
        (-39.96, 2.028, None),
        (-34.456, 1.0, (1.6968, 55.53)),
        (31.788, d29, None),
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
