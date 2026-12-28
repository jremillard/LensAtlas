"""US9509912B2/embodiment-4: zoom lens, 14 elements, 55 to 242 mm, f/4.16 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26
    1: (55.0, 4.16, 13.95, 7.0, 30.11, 23.11, 4.0, 43.47),
    2: (137.0, 5.75, 6.69, 33.98, 8.11, 17.74, 7.8, 67.04),
    3: (242.0, 5.88, 3.23, 58.0, 1.0, 19.07, 2.0, 78.61),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (145.876, 3.06, (1.48749, 70.2)),  # 1
        (526.699, 0.15, None),
        (91.482, 1.5, (1.59271, 35.3)),
        (46.566, 6.92, (1.497, 81.5)),
        (-457.579, d5, None),  # 5
        (1220.841, 1.0, (1.71659, 55.5)),
        (19.681, 2.43, (1.80809, 22.8)),
        (39.993, 2.51, None),
        (-36.479, 1.2, (1.78879, 47.6)),
        (-257.07, d10, None),  # 10
        (0.0, 1.26, None),  # 11: stop
        (99.885, 2.41, (1.736, 48.7)),
        (-67.545, 5.0, None),
        (34.882, 5.68, (1.497, 81.5)),
        (-44.225, 1.0, (1.90366, 31.3)),  # 15
        (179.893, d16, None),
        (309.116, 1.5, (1.84586, 24.5)),
        (39.894, 1.15, None),
        (105.376, 4.55, (1.51726, 52.5)),
        (-40.778, 0.5, None),  # 20
        (28.874, 3.82, (1.57108, 39)),
        (4114.716, d22, None),
        (-140.662, 1.81, (1.66336, 31.1)),
        (-41.765, 4.55, None),
        (-33.416, 0.7, (1.62449, 62.8)),  # 25
        (44.523, d26, None),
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
