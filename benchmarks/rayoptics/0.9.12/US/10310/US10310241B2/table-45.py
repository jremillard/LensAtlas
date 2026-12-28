"""US10310241B2/table-45: zoom lens, 13 elements, 55.319 to 222.785 mm, f/4.1 to 6.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23
    1: (55.319, 4.1, 14.9, 4.4, 39.945, 40.22688),
    2: (99.962, 4.6, 8.1, 32.812, 24.312, 48.455416),
    3: (222.785, 6.35, 3.6, 48.147, 2.0, 77.772841),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.329, 4.529, (1.7725, 49.6)),  # 1
        (983.202, 0.15, None),
        (107.046, 1.7, (1.72047, 34.71)),
        (41.69, 6.874, (1.497, 81.55)),
        (156.582, d5, None),  # 5
        (-541.0, 1.2, (1.788, 47.37)),
        (24.16, 4.2, (1.84666, 23.78)),
        (75.055, 2.806, None),
        (-55.52, 1.5, (1.816, 46.62)),
        (551.971, d10, None),  # 10
        (0.0, 1.7, None),  # 11: stop
        (109.153, 4.056, (1.618, 63.33)),
        (-64.888, 0.1, None),
        (23.204, 6.106, (1.497, 81.55)),
        (-44.037, 1.2, (1.85026, 32.27)),  # 15
        (58.912, 16.952, None),
        (75.831, 3.45, (1.834, 37.16)),
        (-27.995, 1.2, (1.61772, 49.81)),
        (-71.414, 9.369, None),
        (-21.513, 1.5, (1.883, 40.76)),  # 20
        (59.394, 0.2, None),
        (51.421, 2.633, (1.60562, 43.7)),
        (-50.348, d23, None),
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
