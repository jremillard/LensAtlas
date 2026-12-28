"""US9798122B2/table-16: zoom lens, 19 elements, 72.1 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d23, d36
    1: (72.1, 2.9, 17.1, 3.48, 26.77, 9.22, 31.86, 47.720753),
    2: (100.0, 2.9, 12.2, 19.67, 21.33, 11.87, 18.45, 47.728579),
    3: (194.0, 2.9, 6.2, 40.33, 4.0, 25.2, 1.8, 47.724487),
}


def rows(d8, d16, d21, d23, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (268.211, 2.1, (1.834, 37.2)),  # 1
        (77.688, 0.2, None),
        (78.47, 9.1, (1.497, 81.6)),
        (300.0, 0.5, None),
        (92.628, 11.7, (1.43875, 95)),  # 5
        (-276.712, 0.2, None),
        (91.695, 7.3, (1.59522, 67.7)),
        (398.949, d8, None),
        (-533.916, 5.1, (1.9165, 31.6)),
        (-61.11, 1.4, (1.816, 46.6)),  # 10
        (61.11, 5.4, None),
        (-109.774, 1.3, (1.59522, 67.7)),
        (46.933, 7.0, (1.80518, 25.4)),
        (-254.3, 2.2, None),
        (-72.191, 1.1, (1.83481, 42.7)),  # 15
        (170.851, d16, None),
        (153.851, 6.5, (1.804, 46.6)),
        (-72.797, 0.2, None),
        (428.584, 7.3, (1.497, 81.6)),
        (-49.133, 1.4, (1.84666, 23.8)),  # 20
        (-119.634, d21, None),
        (-72.589, 1.5, (1.61272, 58.7)),
        (-4319.637, d23, None),
        (0.0, 1.2, None),  # 24: stop
        (32.92, 8.2, (1.59522, 67.7)),  # 25
        (-264.639, 0.1, None),
        (35.157, 4.5, (1.43875, 95)),
        (90.333, 2.1, None),
        (-193.592, 1.3, (1.7859, 44.2)),
        (37.027, 17.4, None),  # 30
        (83.055, 6.0, (1.59522, 67.7)),
        (-83.055, 9.0, None),
        (-25.707, 1.3, (1.816, 46.6)),
        (-91.405, 0.2, None),
        (-274.911, 3.6, (1.9165, 31.6)),  # 35
        (-62.715, d36, None),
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
