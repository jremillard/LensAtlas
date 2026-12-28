"""US12769096B2/example-1: zoom lens, 19 elements, 73.68 to 194.48 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d13, d20, d23, d30, d33
    1: (73.68, 4.1, 16.36, 1.47, 22.24, 23.8, 1.44, 17.73, 49.13),
    2: (132.98, 4.1, 9.24, 14.57, 9.13, 10.31, 14.93, 10.8, 56.05),
    3: (194.48, 4.1, 6.35, 22.17, 1.53, 13.02, 12.21, 1.07, 65.78),
}


def rows(d7, d13, d20, d23, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.37, 3.87, (1.48749, 70.2)),  # 1
        (215.944, 0.15, None),
        (77.65, 4.12, (1.497, 81.5)),
        (159.044, 0.15, None),
        (42.92, 1.7, (1.7888, 28.4)),  # 5
        (31.986, 10.99, (1.497, 81.5)),
        (313.86, d7, None),
        (138.509, 0.8, (1.72916, 54.7)),
        (23.206, 9.97, None),
        (-47.237, 0.8, (1.755, 52.3)),  # 10
        (85.045, 5.53, None),
        (79.312, 2.45, (1.85896, 22.7)),
        (-590.72, d13, None),
        (161.595, 5.86, (1.6727, 32.1)),
        (-31.634, 1.2, (1.95375, 32.3)),  # 15
        (-90.849, 1.33, None),
        (0.0, 1.0, None),  # 17: stop
        (55.612, 1.0, (1.95375, 32.3)),
        (35.567, 6.55, (1.48749, 70.2)),
        (-100.046, d20, None),  # 20
        (-156.178, 1.0, (1.51742, 52.4)),
        (44.022, 6.28, (1.497, 81.5)),
        (-59.792, d23, None),
        (-68.122, 2.64, (1.92286, 20.9)),
        (-44.268, 0.15, None),  # 25
        (53.712, 5.28, (1.497, 81.5)),
        (-39.532, 1.4, (2.001, 29.1)),
        (32.214, 0.15, None),
        (32.345, 5.3, (1.95375, 32.3)),
        (-138.302, d30, None),  # 30
        (-127.779, 1.54, (1.89286, 20.4)),
        (-72.23, 1.0, (1.48749, 70.2)),
        (33.296, d33, None),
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
