"""US9798122B2/table-22: zoom lens, 19 elements, 72.11 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d22, d35
    1: (72.11, 2.9, 17.1, 2.4, 20.25, 37.2, 41.549553),
    2: (119.99, 2.9, 10.1, 34.74, 13.38, 11.74, 41.542005),
    3: (194.0, 2.9, 6.2, 54.8, 2.0, 3.04, 41.563526),
}


def rows(d7, d15, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (702.779, 3.0, (1.72342, 38)),  # 1
        (91.358, 10.16, (1.497, 81.6)),
        (1501.767, 2.66, None),
        (122.662, 8.62, (1.49782, 82.6)),
        (-465.13, 0.2, None),  # 5
        (129.226, 6.22, (1.618, 63.4)),
        (826.842, d7, None),
        (-391.287, 5.38, (1.834, 37.2)),
        (-43.814, 1.3, (1.7741, 47.3)),
        (70.787, 3.11, None),  # 10
        (-253.41, 1.3, (1.618, 63.4)),
        (38.65, 5.37, (1.80518, 25.4)),
        (286.481, 3.12, None),
        (-68.554, 1.3, (1.804, 46.6)),
        (160.382, d15, None),  # 15
        (309.125, 4.25, (1.729, 54.6)),
        (-109.742, 0.1, None),
        (1760.334, 6.46, (1.497, 81.6)),
        (-44.675, 1.3, (1.904, 27.2)),
        (-65.041, 14.04, None),  # 20
        (-66.044, 1.49, (1.7, 44.2)),
        (-80.49, d22, None),
        (0.0, 0.0, None),  # 23: stop
        (42.674, 6.97, (1.618, 63.4)),
        (-776.064, 0.1, None),  # 25
        (41.881, 5.88, (1.497, 81.6)),
        (104.211, 1.62, None),
        (-723.179, 1.4, (1.69, 35.1)),
        (43.912, 32.21, None),
        (102.186, 4.27, (1.618, 63.4)),  # 30
        (-134.02, 9.29, None),
        (-31.937, 1.2, (1.804, 46.6)),
        (-96.796, 0.2, None),
        (144.464, 5.4, (1.77742, 26.8)),
        (-1415.259, d35, None),  # 35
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
