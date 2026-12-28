"""US11175485B2/example-7: zoom lens, 17 elements, 72.1 to 292 mm, f/4.61 to 5.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d26, d30
    1: (72.1, 4.61, 16.76, 2.0, 43.342, 2.0, 19.235, 38.522777),
    2: (99.9, 4.79, 11.95, 25.429, 33.718, 3.21, 18.025, 41.373574),
    3: (292.0, 5.87, 4.14, 72.273, 2.0, 3.71, 17.525, 61.524976),
}


def rows(d5, d13, d22, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (268.8673, 3.827, (1.48749, 70.31)),  # 1
        (-1922.6559, 0.2, None),
        (111.586, 1.7, (1.62004, 36.4)),
        (61.6123, 8.761, (1.497, 81.73)),
        (-1745.4439, d5, None),  # 5
        (124.2629, 1.0, (1.7725, 49.62)),
        (34.3759, 7.147, None),
        (35.3149, 5.189, (1.60342, 38.03)),
        (-190.5775, 1.0, (1.7725, 49.62)),
        (75.4448, 4.904, None),  # 10
        (-65.296, 1.0, (1.67003, 47.14)),
        (37.2634, 3.301, (1.80518, 25.45)),
        (119.9726, d13, None),
        (80.9765, 3.968, (1.7725, 49.62)),
        (-78.4621, 0.2, None),  # 15
        (33.212, 5.701, (1.497, 81.73)),
        (-56.7466, 1.2, (1.85026, 32.35)),
        (108.8392, 1.685, None),
        (0.0, 18.569, None),  # 19: stop
        (40.1917, 1.2, (1.85026, 32.35)),  # 20
        (18.3878, 4.752, (1.54814, 45.79)),
        (-98.0255, d22, None),
        (-121.4042, 2.367, (1.7552, 27.57)),
        (-36.6433, 2.111, None),
        (-37.5895, 1.0, (1.7725, 49.62)),  # 25
        (35.8631, d26, None),
        (-21.0, 1.3, (1.60311, 60.69)),
        (-30.2149, 0.2, None),
        (95.7916, 3.938, (1.67003, 47.14)),
        (-115.9256, d30, None),  # 30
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
