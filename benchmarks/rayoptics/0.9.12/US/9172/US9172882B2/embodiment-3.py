"""US9172882B2/embodiment-3: zoom lens, 23 elements, 1.001 to 3.138 mm, f/4.14 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d10, d16, d22, d30, d36, d38
    1: (1.0013, 4.13568, 6.6946, 0.0763, 0.0525, 0.251, 0.1288, 0.0801, 0.065, 0.173023),
    2: (1.7725, 4.79331, 3.8152, 0.3779, 0.0954, 0.1307, 0.0927, 0.0222, 0.2347, 0.174113),
    3: (3.1375, 5.7696, 2.1755, 0.6109, 0.0812, 0.0165, 0.0153, 0.0215, 0.4421, 0.174185),
}


def rows(d6, d10, d16, d22, d30, d36, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.9453, 0.0608, (1.48749, 70.4)),  # 1
        (-15.8871, 0.0064, None),
        (0.6881, 0.014, (1.834, 37.3)),
        (0.4529, 0.0001, (1.56732, 42.8)),
        (0.4529, 0.0857, (1.497, 81.6)),  # 5
        (2.3677, d6, None),
        (-1.3162, 0.0086, (1.73604, 32.8)),
        (0.3677, 0.0091, None),
        (0.3645, 0.026, (1.94595, 18)),
        (1.3054, d10, None),  # 10
        (1.4679, 0.0155, (1.66839, 53.7)),
        (-1266.2557, 0.0001, (1.56732, 42.8)),
        (-1266.2557, 0.0086, (1.68157, 33.4)),
        (0.2958, 0.1567, None),
        (0.4679, 0.0468, (1.67887, 49.4)),  # 15
        (-1.9322, d16, None),
        (0.0, 0.0106, None),  # 17: stop
        (0.3908, 0.0086, (1.90498, 23)),
        (0.2133, 0.0489, (1.5451, 67.4)),
        (-1.1605, 0.0022, None),  # 20
        (0.8351, 0.0184, (1.68131, 57.1)),
        (-15.4563, d22, None),
        (220.333, 0.0086, (1.91082, 35.2)),
        (0.2874, 0.0087, None),
        (-7.7341, 0.0134, (1.94468, 18.3)),  # 25
        (-0.4923, 0.0001, (1.56732, 42.8)),
        (-0.4923, 0.0086, (1.81439, 37.5)),
        (1.1744, 0.0159, None),
        (0.3242, 0.0207, (1.80716, 42.6)),
        (12.7005, d30, None),  # 30
        (-4.9209, 0.0086, (1.91082, 35.2)),
        (0.2903, 0.0001, (1.56732, 42.8)),
        (0.2903, 0.0329, (1.64138, 30.5)),
        (-0.2506, 0.0279, None),
        (-0.2204, 0.0086, (1.91082, 35.2)),  # 35
        (1.0428, d36, None),
        (-64.3628, 0.0253, (1.91041, 18.6)),
        (-0.6333, d38, None),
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
