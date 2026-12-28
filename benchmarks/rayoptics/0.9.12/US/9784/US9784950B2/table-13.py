"""US9784950B2/table-13: zoom lens, 14 elements, 15.29 to 43.2 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.29, 2.9, 17.9, 2.5, 12.56, 6.4, 5.502365),
    2: (26.0, 2.9, 10.4, 11.73, 8.72, 1.0, 5.507931),
    3: (43.2, 2.9, 6.1, 17.4, 1.6, 2.46, 5.502466),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.158, 1.2, (1.8081, 22.8)),  # 1
        (38.658, 3.7, (1.497, 81.6)),
        (-222.787, 4.41, None),
        (22.703, 3.3, (1.48749, 70.2)),
        (111.448, d5, None),  # 5
        (-51.534, 0.9, (1.755, 52.3)),
        (10.958, 1.4, None),
        (-18.976, 1.0, (1.72916, 54.7)),
        (-43.739, 0.1, None),
        (16.919, 2.0, (1.84666, 23.8)),  # 10
        (500.0, 0.9, (1.72916, 54.7)),
        (26.515, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (62.812, 2.4, (1.60311, 60.7)),
        (-11.557, 0.9, (1.85026, 32.3)),  # 15
        (-26.419, d16, None),
        (10.989, 2.1, (1.618, 63.4)),
        (413.942, 0.1, None),
        (12.126, 2.98, (1.43875, 95)),
        (-39.367, 1.0, (1.7432, 49.3)),  # 20
        (10.186, 3.08, None),
        (20.988, 4.09, (1.804, 46.6)),
        (-27.625, 1.41, None),
        (-8.539, 0.95, (1.8, 29.9)),
        (-22.601, 5.0, None),  # 25
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, d27, None),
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
