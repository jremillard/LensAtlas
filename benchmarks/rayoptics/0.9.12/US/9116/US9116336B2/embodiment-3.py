"""US9116336B2/embodiment-3: zoom lens, 29 elements, 6.4 to 193.6 mm, f/1.8 to 2.24. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 37

POSITIONS = {  # focal length, F-number, half field, d15, d25, d33, d36, d53
    1: (6.4, 1.8, 40.68, 1.2, 151.56, 3.0, 4.34, 13.294139),
    2: (118.0, 1.8, 2.67, 100.81, 22.58, 14.87, 21.83, 13.276884),
    3: (193.6, 2.24, 1.63, 108.34, 5.62, 8.19, 37.94, 13.294915),
}


def rows(d15, d25, d33, d36, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (518.906, 4.7, (1.816, 46.6)),  # 1
        (123.591, 29.28, None),
        (-284.158, 4.5, (1.883, 40.8)),
        (477.341, 1.0, None),
        (293.44, 9.26, (1.80518, 25.4)),  # 5
        (882.797, 10.0, None),
        (-2699.722, 14.81, (1.497, 81.5)),
        (-190.955, 0.5, None),
        (211.64, 4.4, (1.80518, 25.4)),
        (140.247, 26.22, (1.43875, 94.9)),  # 10
        (-291.07, 5.0, None),
        (219.003, 18.11, (1.59522, 67.7)),
        (-410.804, 0.15, None),
        (112.272, 14.55, (1.497, 81.5)),
        (304.474, d15, None),  # 15
        (87.108, 1.5, (1.883, 40.8)),
        (38.063, 4.0, None),
        (92.382, 1.5, (1.7725, 49.6)),
        (58.152, 8.24, None),
        (-39.868, 1.5, (1.883, 40.8)),  # 20
        (289.871, 1.0, None),
        (-3705.734, 5.78, (1.92286, 18.9)),
        (-46.779, 0.1, None),
        (-67.914, 1.5, (1.816, 46.6)),
        (515.522, d25, None),  # 25
        (-60.113, 1.95, (1.69895, 30.1)),
        (520.488, 10.32, (1.58913, 61.1)),
        (-38.307, 0.15, None),
        (149.316, 8.94, (1.618, 63.3)),
        (-51.882, 2.0, (1.84666, 23.8)),  # 30
        (-132.999, 0.15, None),
        (54.491, 6.43, (1.618, 63.3)),
        (-838.875, d33, None),
        (-369.746, 1.5, (1.755, 52.3)),
        (34.024, 4.07, (1.92286, 18.9)),  # 35
        (57.34, d36, None),
        (0.0, 6.7, None),  # 37: stop
        (-21.444, 1.8, (1.755, 52.3)),
        (74.454, 7.36, (1.72825, 28.5)),
        (-28.037, 25.0, None),  # 40
        (-36.305, 1.8, (1.755, 52.3)),
        (57.433, 8.55, (1.54814, 45.8)),
        (-24.419, 0.5, None),
        (-92.521, 1.8, (1.834, 37.2)),
        (34.029, 7.7, (1.48749, 70.2)),  # 45
        (-50.052, 0.5, None),
        (-240.047, 6.93, (1.497, 81.5)),
        (-25.36, 1.8, (1.80518, 25.4)),
        (-44.01, 1.0, None),
        (46.394, 7.27, (1.48749, 70.2)),  # 50
        (-59.416, 3.0, None),
        (0.0, 50.0, (1.51633, 64.2)),
        (0.0, d53, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
