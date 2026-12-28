"""US10310241B2/table-21: zoom lens, 18 elements, 199.85 to 399.85 mm, f/4 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d10, d20, d28, d33
    1: (199.85, 4.0, 6.2, 7.167, 2.848, 18.37, 47.517, 37.597994),
    2: (300.509, 4.78, 4.1, 29.997, 2.787, 36.866, 18.586, 64.084827),
    3: (399.85, 5.85, 3.1, 36.596, 3.86, 43.957, 1.181, 95.264415),
}


def rows(d5, d10, d20, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.092, 9.232, (1.51633, 64.14)),  # 1
        (554.79, 0.15, None),
        (122.914, 2.0, (1.8044, 39.58)),
        (52.621, 13.576, (1.497, 81.55)),
        (931.131, d5, None),  # 5
        (-637.805, 2.0, (1.762, 40.1)),
        (94.934, 5.356, (1.84666, 23.78)),
        (-944.748, 4.713, None),
        (-129.931, 2.0, (1.71736, 29.52)),
        (-933.933, d10, None),  # 10
        (77.506, 6.2, (1.7725, 49.6)),
        (-768.348, 5.06, None),
        (519.703, 2.2, (1.72047, 34.71)),
        (48.529, 1.482, None),
        (41.922, 5.0, (1.48749, 70.24)),  # 15
        (74.46, 7.74, None),
        (0.0, 2.375, None),  # 17: stop
        (137.306, 4.82, (1.71736, 29.52)),
        (-69.45, 1.44, (1.65844, 50.88)),
        (46.122, d20, None),  # 20
        (7259.316, 3.38, (1.65412, 39.68)),
        (-120.548, 3.89, None),
        (-33.907, 4.03, (1.72342, 37.96)),
        (99.779, 2.25, None),
        (183.18, 5.88, (1.59522, 67.73)),  # 25
        (-44.994, 0.45, None),
        (95.346, 8.154, (1.48749, 70.24)),
        (-51.532, d28, None),
        (-81.811, 1.2, (1.8044, 39.58)),
        (52.281, 8.8, (1.6727, 32.1)),  # 30
        (-50.135, 1.92, None),
        (-62.128, 1.2, (1.6516, 58.55)),
        (501.405, d33, None),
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
