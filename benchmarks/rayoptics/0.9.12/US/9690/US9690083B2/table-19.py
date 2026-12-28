"""US9690083B2/table-19: zoom lens, 14 elements, 15.45 to 43.3 mm, f/2.9. RayOptics 0.9.12.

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
    1: (15.45, 2.9, 17.4, 2.6, 8.25, 7.57, 2.961405),
    2: (26.0, 2.9, 10.2, 10.6, 5.8, 2.02, 2.959231),
    3: (43.3, 2.9, 6.0, 15.36, 1.73, 1.32, 2.964236),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.193, 1.2, (1.8081, 22.8)),  # 1
        (30.335, 4.3, (1.497, 81.6)),
        (-443.863, 3.91, None),
        (23.306, 3.9, (1.497, 81.6)),
        (230.761, d5, None),  # 5
        (-55.437, 0.9, (1.816, 46.6)),
        (17.822, 0.7, None),
        (-1676.358, 1.0, (1.7725, 49.6)),
        (8.22, 2.5, (1.84666, 23.8)),
        (94.632, 0.8, None),  # 10
        (-22.977, 0.9, (1.816, 46.6)),
        (83.527, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (40.633, 2.9, (1.6968, 55.5)),
        (-9.045, 0.9, (1.85026, 32.3)),  # 15
        (-21.935, d16, None),
        (12.845, 5.5, (1.5924, 68.3)),
        (26.655, 0.1, None),
        (9.6, 3.4, (1.497, 81.6)),
        (159.172, 1.0, (1.8061, 33.3)),  # 20
        (8.174, 0.65, None),
        (14.881, 2.6, (1.83481, 42.7)),
        (-34.835, 2.0, None),
        (-9.404, 1.0, (1.713, 53.9)),
        (-16.184, 7.27, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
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
