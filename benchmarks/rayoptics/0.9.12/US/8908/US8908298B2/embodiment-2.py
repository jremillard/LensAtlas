"""US8908298B2/embodiment-2: zoom lens, 14 elements, 15.3 to 44.1 mm, f/2.8 to 3.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d25, d29
    1: (15.3, 2.8, 19.0, 3.4, 3.919, 6.112, 12.97, 0.529541),
    2: (26.0, 3.2, 10.9, 19.692, 2.729, 2.484, 14.754, 0.529245),
    3: (44.1, 3.4, 6.3, 33.068, 1.25, 0.6, 15.215, 0.529391),
}


def rows(d5, d12, d16, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (222.552, 1.0, (1.834, 37.3)),  # 1
        (51.255, 4.465, (1.497, 81.6)),
        (-78.678, 1.682, None),
        (35.854, 3.48, (1.497, 81.6)),
        (137.718, d5, None),  # 5
        (-73.922, 0.9, (1.72916, 54.7)),
        (32.989, 0.601, None),
        (-91.589, 1.0, (1.65132, 57.7)),
        (8.63, 2.431, (1.84533, 29.4)),
        (50.943, 3.644, None),  # 10
        (-18.067, 0.9, (1.70025, 55.4)),
        (39.329, d12, None),
        (0.0, 1.4, None),  # 13: stop
        (37.781, 2.457, (1.48759, 70.3)),
        (-8.412, 0.9, (1.80463, 45.2)),  # 15
        (-16.728, d16, None),
        (13.683, 2.714, (1.772, 49.7)),
        (-303.835, 0.12, None),
        (10.757, 3.008, (1.497, 81.6)),
        (-43.872, 1.4, (1.805, 34.7)),  # 20
        (8.197, 1.017, None),
        (27.395, 2.195, (1.83391, 42.1)),
        (-20.136, 1.434, None),
        (-9.233, 4.371, (1.847, 23.8)),
        (-14.029, d25, None),  # 25
        (0.0, 0.55, (1.51633, 64.1)),
        (0.0, 2.02, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d29, None),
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
