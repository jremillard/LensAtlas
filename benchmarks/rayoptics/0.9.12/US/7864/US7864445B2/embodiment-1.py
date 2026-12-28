"""US7864445B2/embodiment-1: zoom lens, 23 elements, 72.12 to 193.98 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d6, d10, d17, d22, d42
    1: (72.12, 2.9, 16.7, 10.72, 1.58, 29.09, 17.39, 54.001906),
    2: (135.0, 2.9, 9.1, 26.51, 13.45, 14.44, 4.38, 54.002566),
    3: (193.98, 2.9, 6.35, 33.79, 17.3, 1.09, 6.62, 53.973538),
}


def rows(d6, d10, d17, d22, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (289.168, 2.8, (1.7495, 35.3)),  # 1
        (113.925, 0.96, None),
        (136.073, 8.52, (1.497, 81.5)),
        (-299.563, 0.1, None),
        (73.1, 6.66, (1.497, 81.5)),  # 5
        (190.324, d6, None),
        (51.002, 2.2, (1.80518, 25.4)),
        (43.113, 1.55, None),
        (51.352, 8.51, (1.497, 81.5)),
        (-15551.359, d10, None),  # 10
        (-1008.202, 1.4, (1.804, 46.6)),
        (34.486, 5.76, None),
        (-81.184, 1.4, (1.497, 81.5)),
        (37.378, 5.33, (1.84666, 23.9)),
        (352.647, 2.83, None),  # 15
        (-57.635, 1.4, (1.6968, 55.5)),
        (-199731.253, d17, None),
        (153.392, 5.04, (1.6779, 55.3)),
        (-90.419, 0.15, None),
        (1051.897, 6.5, (1.497, 81.5)),  # 20
        (-41.538, 1.45, (1.834, 37.2)),
        (-104.544, d22, None),
        (0.0, 0.39, None),  # 23: stop
        (59.41, 3.24, (1.804, 46.6)),
        (173.026, 0.49, None),  # 25
        (42.341, 3.38, (1.7725, 49.6)),
        (62.133, 1.85, None),
        (350.253, 1.6, (1.74, 28.3)),
        (34.471, 6.87, (1.497, 81.5)),
        (-135.21, 3.7, None),  # 30
        (260.157, 3.69, (1.80518, 25.4)),
        (-64.844, 1.4, (1.58313, 59.4)),
        (33.633, 4.89, None),
        (-67.742, 1.4, (1.744, 44.8)),
        (1881.652, 3.46, None),  # 35
        (192.183, 4.01, (1.804, 46.6)),
        (-73.493, 2.48, None),
        (164.169, 8.87, (1.48749, 70.2)),
        (-29.142, 2.0, (1.834, 37.2)),
        (-391.79, 4.9, None),  # 40
        (78.138, 3.4, (1.834, 37.2)),
        (306.537, d42, None),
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
