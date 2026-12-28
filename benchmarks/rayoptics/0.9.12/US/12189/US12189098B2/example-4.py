"""US12189098B2/example-4: zoom lens, 13 elements, 94.36 to 147.42 mm, f/4.12 to 4.64. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d21, d23
    1: (94.36, 4.12, 6.46, 1.6, 16.56, 31.5, 17.22),
    2: (118.27, 4.63, 5.08, 8.78, 9.38, 20.15, 28.57),
    3: (147.42, 4.64, 4.06, 14.65, 3.51, 16.03, 32.69),
}


def rows(d7, d12, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (173.951, 3.29, (1.497, 81.6)),  # 1
        (-173.951, 0.2, None),
        (36.009, 1.2, (1.76182, 26.5)),
        (31.126, 6.59, (1.497, 81.6)),
        (164.821, 22.99, None),  # 5
        (-369.147, 1.2, (1.69895, 30.1)),
        (49.265, d7, None),
        (28.138, 0.8, (1.5168, 64.2)),
        (24.125, 1.79, None),
        (-33.276, 0.7, (1.83481, 42.7)),  # 10
        (21.542, 1.39, (1.94594, 18)),
        (61.963, d12, None),
        (0.0, 0.68, None),  # 13: stop
        (41.273, 3.99, (1.6968, 55.5)),
        (-36.994, 0.19, None),  # 15
        (31.334, 3.59, (1.62041, 60.3)),
        (-23.866, 0.8, (1.92286, 18.9)),
        (337.121, 4.0, None),
        (29.813, 2.47, (1.92286, 18.9)),
        (-23.865, 0.7, (1.90366, 31.3)),  # 20
        (17.305, d21, None),
        (-55.688, 2.7, (1.48749, 70.2)),
        (-27.644, d23, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
