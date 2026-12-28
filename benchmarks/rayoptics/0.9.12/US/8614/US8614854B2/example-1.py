"""US8614854B2/example-1: zoom lens, 19 elements, 72.2 to 290 mm, f/4.2 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d34
    1: (72.2, 4.2, 16.68, 2.78, 26.47, 6.01, 16.39, 11.97, 46.746198),
    2: (135.0, 4.67, 9.1, 32.18, 14.15, 24.56, 10.16, 10.82, 47.848169),
    3: (290.0, 5.86, 4.27, 56.78, 1.28, 44.99, 2.6, 1.3, 57.469551),
}


def rows(d5, d10, d16, d19, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.444, 6.5, (1.48749, 70.2)),  # 1
        (54691.362, 0.15, None),
        (97.867, 2.4, (1.6134, 44.3)),
        (43.715, 9.82, (1.497, 81.5)),
        (337.72, d5, None),  # 5
        (-358.052, 1.3, (1.83481, 42.7)),
        (48.879, 3.36, None),
        (-47.573, 1.2, (1.63854, 55.4)),
        (57.047, 2.9, (1.84666, 23.8)),
        (-351.696, d10, None),  # 10
        (119.293, 4.28, (1.497, 81.5)),
        (-55.282, 0.15, None),
        (79.913, 4.69, (1.60311, 60.6)),
        (-46.795, 1.3, (1.85026, 32.3)),
        (-361.577, 1.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-40.084, 1.2, (1.70154, 41.2)),
        (37.914, 3.81, (1.80518, 25.4)),
        (-151.434, d19, None),
        (-236.025, 2.9, (1.6968, 55.5)),  # 20
        (-45.412, 0.15, None),
        (91.423, 4.77, (1.60311, 60.6)),
        (-33.874, 1.2, (1.84666, 23.8)),
        (-204.484, 0.15, None),
        (56.181, 2.32, (1.7725, 49.6)),  # 25
        (166.987, d26, None),
        (105.084, 1.2, (1.883, 40.8)),
        (30.346, 4.69, None),
        (-141.521, 2.99, (1.80518, 25.4)),
        (-35.789, 3.64, None),  # 30
        (-31.158, 1.2, (1.883, 40.8)),
        (177.055, 2.14, None),
        (62.632, 3.42, (1.69895, 30.1)),
        (-205.77, d34, None),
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
