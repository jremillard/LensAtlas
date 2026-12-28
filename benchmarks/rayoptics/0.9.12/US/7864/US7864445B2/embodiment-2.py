"""US7864445B2/embodiment-2: zoom lens, 23 elements, 72.14 to 193.97 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d6, d10, d17, d23, d43
    1: (72.14, 2.9, 16.7, 10.68, 1.58, 28.81, 18.32, 54.049709),
    2: (135.0, 2.9, 9.1, 26.38, 13.38, 14.37, 5.25, 54.060692),
    3: (193.97, 2.9, 6.35, 33.38, 17.34, 1.08, 7.59, 54.059644),
}


def rows(d6, d10, d17, d23, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (314.575, 2.8, (1.7495, 35.3)),  # 1
        (117.542, 0.96, None),
        (141.139, 8.36, (1.497, 81.5)),
        (-300.657, 0.15, None),
        (75.124, 6.81, (1.497, 81.5)),  # 5
        (218.609, d6, None),
        (51.382, 2.3, (1.80518, 25.4)),
        (43.18, 1.43, None),
        (50.611, 8.6, (1.497, 81.5)),
        (33115.608, d10, None),  # 10
        (-1003.993, 1.4, (1.804, 46.6)),
        (34.333, 5.79, None),
        (-81.909, 1.4, (1.497, 81.5)),
        (36.914, 5.39, (1.84666, 23.9)),
        (341.176, 2.84, None),  # 15
        (-57.998, 1.4, (1.6968, 55.5)),
        (3742.48, d17, None),
        (169.934, 4.88, (1.6779, 55.3)),
        (-93.961, 0.15, None),
        (594.797, 6.28, (1.43387, 95.1)),  # 20
        (-45.332, 0.09, None),
        (-44.317, 1.6, (1.801, 35)),
        (-93.196, d23, None),
        (0.0, 0.4, None),  # 24: stop
        (52.86, 3.55, (1.804, 46.6)),  # 25
        (160.464, 0.2, None),
        (51.23, 3.52, (1.7725, 49.6)),
        (82.622, 1.7, None),
        (4742.17, 1.6, (1.74, 28.3)),
        (37.278, 7.58, (1.497, 81.5)),  # 30
        (-114.057, 3.2, None),
        (205.849, 3.65, (1.80518, 25.4)),
        (-72.004, 1.4, (1.58313, 59.4)),
        (33.673, 4.87, None),
        (-69.3, 1.4, (1.744, 44.8)),  # 35
        (1788.356, 3.46, None),
        (181.747, 3.83, (1.804, 46.6)),
        (-82.196, 3.16, None),
        (265.558, 8.91, (1.48749, 70.2)),
        (-27.996, 2.0, (1.834, 37.2)),  # 40
        (-193.24, 5.0, None),
        (81.384, 3.31, (1.834, 37.2)),
        (307.388, d43, None),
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
