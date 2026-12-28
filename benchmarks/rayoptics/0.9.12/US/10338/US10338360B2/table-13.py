"""US10338360B2/table-13: zoom lens, 14 elements, 55.918 to 288.865 mm, f/4.5 to 6.6. RayOptics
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
    1: (55.918, 4.5, 14.6, 14.862, 33.68, 8.044, 3.01, 51.995941),
    2: (99.787, 5.15, 8.0, 50.781, 24.407, 6.911, 3.088, 62.321878),
    3: (288.865, 6.6, 2.8, 89.532, 3.0, 9.036, 4.823, 79.876936),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.045, 5.94, (1.48749, 70.24)),  # 1
        (3575.886, 0.15, None),
        (103.355, 1.7, (1.7859, 44.2)),
        (43.306, 8.27, (1.48749, 70.24)),
        (230.704, d5, None),  # 5
        (-331.517, 1.2, (1.7859, 44.2)),
        (17.191, 2.96, (1.84666, 23.78)),
        (81.364, 2.101, None),
        (-47.539, 1.1, (1.91082, 35.25)),
        (203.654, d10, None),  # 10
        (166.532, 3.22, (1.72916, 54.68)),
        (-97.847, 0.4, None),
        (26.367, 4.92, (1.497, 81.55)),
        (-38.149, 1.2, (1.8061, 33.27)),
        (650.959, 2.7, None),  # 15
        (0.0, d16, None),  # 16: stop
        (65.122, 1.1, (1.8061, 33.27)),
        (25.718, 1.242, None),
        (105.74, 4.54, (1.58913, 61.13)),
        (-50.907, 0.2, None),  # 20
        (24.182, 3.73, (1.58313, 59.37)),
        (-485.636, d22, None),
        (-115.093, 2.11, (1.84666, 23.78)),
        (-37.242, 1.952, None),
        (-33.786, 1.0, (1.755, 52.32)),  # 25
        (31.19, d26, None),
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
