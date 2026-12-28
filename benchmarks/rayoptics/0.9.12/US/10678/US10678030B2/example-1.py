"""US10678030B2/example-1: zoom lens, 15 elements, 71.4 to 294 mm, f/4.56 to 5.89. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d26
    1: (71.4, 4.56, 11.41, 2.881, 29.543, 45.318382),
    2: (100.0, 4.26, 8.02, 37.56, 26.683, 39.420535),
    3: (294.0, 5.89, 2.73, 65.654, 2.0, 70.081949),
}


def rows(d5, d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.1552, 6.167, (1.5168, 63.88)),  # 1
        (-844.6033, 0.204, None),
        (92.5357, 1.5, (1.64769, 33.73)),
        (45.6802, 6.598, (1.48749, 70.31)),
        (154.0927, d5, None),  # 5
        (-211.4795, 1.0, (1.6968, 55.52)),
        (22.5821, 3.677, (1.80518, 25.45)),
        (60.3602, 2.652, None),
        (-46.9021, 1.0, (1.7725, 49.62)),
        (299.7358, d10, None),  # 10
        (48.8916, 3.796, (1.6968, 55.52)),
        (-131.4333, 1.0, None),
        (0.0, 1.0, None),  # 13: stop
        (39.8799, 4.932, (1.6968, 55.52)),
        (-49.6069, 1.0, (1.85026, 32.35)),  # 15
        (72.3703, 8.805, None),
        (57.3477, 1.0, (1.801, 34.92)),
        (18.1075, 6.038, (1.48749, 70.31)),
        (-116.1586, 0.2, None),
        (26.5494, 3.513, (1.62004, 36.4)),  # 20
        (96.5593, 5.002, None),
        (-119.7021, 3.51, (1.7495, 35.25)),
        (-16.6839, 1.0, (1.6968, 55.52)),
        (25.623, 15.836, None),
        (124.9308, 2.143, (1.48749, 70.31)),  # 25
        (-480.8453, d26, None),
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
