"""US9784950B2/table-1: zoom lens, 14 elements, 15.5 to 44.04 mm, f/2.9. RayOptics 0.9.12.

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
    1: (15.5, 2.9, 17.6, 1.65, 9.67, 10.48, 0.557014),
    2: (21.49, 2.9, 12.5, 9.04, 8.0, 4.76, 0.552066),
    3: (44.04, 2.9, 6.0, 18.89, 1.69, 1.22, 0.523546),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.554, 1.2, (1.8081, 22.8)),  # 1
        (31.451, 4.3, (1.497, 81.6)),
        (-2061.947, 4.8, None),
        (31.427, 3.3, (1.48749, 70.2)),
        (390.0, d5, None),  # 5
        (-273.977, 1.0, (1.72916, 54.7)),
        (25.016, 1.0, None),
        (-24.825, 1.0, (1.72916, 54.7)),
        (14.042, 1.0, None),
        (13.805, 2.3, (1.84666, 23.8)),  # 10
        (106.188, 1.0, (1.7725, 49.6)),
        (20.854, d12, None),
        (0.0, 0.9, None),  # 13: stop
        (60.94, 2.6, (1.6968, 55.5)),
        (-10.246, 1.0, (1.85026, 32.3)),  # 15
        (-23.254, d16, None),
        (19.427, 2.2, (1.6968, 55.5)),
        (85.0, 0.3, None),
        (9.058, 3.0, (1.497, 81.6)),
        (74.966, 1.0, (1.72342, 38)),  # 20
        (8.918, 5.2, None),
        (20.735, 2.3, (1.603, 65.5)),
        (-31.228, 2.5, None),
        (-9.86, 1.0, (1.56732, 42.8)),
        (-16.841, 9.28, None),  # 25
        (0.0, 1.05, (1.51633, 64.1)),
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
