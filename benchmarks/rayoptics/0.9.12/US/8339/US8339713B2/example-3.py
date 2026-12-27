"""US8339713B2/example-3: zoom lens, 17 elements, 55.22 to 293.26 mm, f/4.44 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d20, d23, d29
    1: (55.22, 4.44, 14.95, 3.6, 40.01, 12.42, 6.36, 41.38237),
    2: (131.79, 4.85, None, 42.02, 23.72, 12.75, 5.42, 48.43372),
    3: (293.26, 5.88, None, 54.52, 2.4, 14.02, 3.84, 70.428492),
}


def rows(d5, d10, d20, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (258.8169, 4.4, (1.5168, 64.11)),  # 1
        (-258.8169, 0.2, None),
        (73.2475, 2.0, (1.78472, 25.68)),
        (50.6603, 8.2, (1.497, 81.54)),
        (614.5655, d5, None),  # 5
        (-307.1604, 1.2, (1.741, 52.67)),
        (19.8433, 3.86, (1.84666, 23.78)),
        (47.7637, 3.4, None),
        (-53.5015, 1.2, (1.804, 46.57)),
        (184.3593, d10, None),  # 10
        (0.0, 1.8, None),  # 11: stop
        (55.7895, 3.1, (1.6968, 55.52)),
        (-124.374, 0.2, None),
        (61.2057, 3.1, (1.6968, 55.52)),
        (206.589, 0.2, None),  # 15
        (42.8739, 4.8, (1.497, 81.54)),
        (-58.0379, 1.2, (1.90366, 31.27)),
        (37.2068, 0.78, None),
        (26.9337, 4.6, (1.55208, 64.52)),
        (-1082.9155, d20, None),  # 20
        (322.5905, 1.06, (1.741, 52.67)),
        (18.0704, 1.94, (1.9503, 29.37)),
        (29.0384, d23, None),
        (54.0053, 4.5, (1.68893, 31.07)),
        (-27.0985, 3.0, (1.74047, 45.12)),  # 25
        (-54.1321, 2.74, None),
        (-28.5027, 4.0, (1.48749, 70.4)),
        (-15.5068, 2.0, (1.801, 34.96)),
        (-43.4369, d29, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
