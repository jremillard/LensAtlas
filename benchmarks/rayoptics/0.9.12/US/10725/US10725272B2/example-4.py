"""US10725272B2/example-4: zoom lens, 14 elements, 71.4 to 292 mm, f/4.7 to 6.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d24
    1: (71.4, 4.7, 11.39, 3.0, 32.425, 11.493, 39.117242),
    2: (100.0, 4.69, 8.02, 26.086, 27.561, 14.07, 38.517936),
    3: (292.0, 6.48, 2.74, 53.441, 2.0, 16.477, 66.115176),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.4475, 5.443, (1.5168, 63.88)),  # 1
        (-981.169, 0.2, None),
        (146.3378, 1.5, (1.62004, 36.4)),
        (41.2453, 8.0, (1.5168, 63.88)),
        (1154.1773, d5, None),  # 5
        (-105.1301, 1.0, (1.6968, 55.52)),
        (20.4832, 4.124, (1.80518, 25.45)),
        (77.3629, 1.964, None),
        (-62.6354, 1.0, (1.834, 37.18)),
        (142.2611, d10, None),  # 10
        (123.7504, 3.431, (1.58913, 61.22)),
        (-57.1062, d12, None),
        (33.813, 5.634, (1.497, 81.73)),
        (-38.7693, 1.0, (1.80518, 25.45)),
        (-194.5892, 1.688, None),  # 15
        (0.0, 21.0, None),  # 16: stop
        (-99.8095, 3.775, (1.66755, 41.87)),
        (-18.8632, 1.0, (1.58913, 61.22)),
        (36.8056, 2.5, None),
        (34.3226, 3.724, (1.5168, 63.88)),  # 20
        (-51.2601, 11.445, None),
        (-20.6818, 1.0, (1.7725, 49.62)),
        (51.2093, 3.854, (1.60342, 38.03)),
        (-30.0976, d24, None),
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
