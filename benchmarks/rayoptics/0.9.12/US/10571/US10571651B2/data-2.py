"""US10571651B2/data-2: zoom lens, 12 elements, 51.25 to 49.32 mm, f/2.88 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d10, d22
    1: (51.25, 2.88, 32.49, 1e10, 1.0, 7.61, 56.02),
    2: (49.32, 4.7, 32.49, 63.353, 7.61, 1.0, 90.55),
}


def rows(d6, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.59, 2.3, (1.5927, 35.3)),  # 1
        (25.173, 13.07, None),
        (-101.429, 2.2, (1.5927, 35.3)),
        (44.727, 2.99, None),
        (46.27, 13.0, (1.7495, 35.3)),  # 5
        (-100.0, d6, None),
        (75.985, 1.8, (1.65412, 39.7)),
        (29.614, 8.35, None),
        (35.079, 4.9, (1.80518, 25.4)),
        (139.342, d10, None),  # 10
        (50.228, 8.9, (1.497, 81.5)),
        (-26.687, 1.9, (1.85478, 24.8)),
        (-40.548, 0.2, None),
        (27.561, 5.0, (1.48749, 70.2)),
        (74.852, 1.3, (1.7495, 35.3)),  # 15
        (22.455, 8.18, None),
        (0.0, 3.81, None),  # 17: stop
        (-17.787, 1.1, (1.95375, 32.3)),
        (149.117, 5.6, (1.497, 81.5)),
        (-20.853, 0.2, None),  # 20
        (-738.166, 4.3, (1.95375, 32.3)),
        (-37.145, d22, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
