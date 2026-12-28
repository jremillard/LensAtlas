"""US8913328B2/table-4: zoom lens, 16 elements, 15.45 to 43.66 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d12, d18, d33
    1: (15.45, 2.9, 17.5, 1.19, 10.72, 6.89, 0.525839),
    2: (26.0, 2.9, 10.2, 10.63, 7.23, 0.94, 0.52415),
    3: (43.66, 2.9, 6.0, 15.9, 1.49, 1.4, 0.532575),
}


def rows(d7, d12, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-119.189, 1.1, (1.6398, 34.5)),  # 1
        (40.882, 4.59, (1.497, 81.6)),
        (-82.262, 0.1, None),
        (67.349, 2.9, (1.48749, 70.4)),
        (-204.758, 4.99, None),  # 5
        (25.128, 3.48, (1.497, 81.6)),
        (380.221, d7, None),
        (-99.86, 1.0, (1.83481, 42.7)),
        (6.217, 2.0, (1.84666, 23.8)),
        (20.055, 0.91, None),  # 10
        (-19.872, 0.8, (1.72916, 54.7)),
        (112.744, d12, None),
        (-54.483, 1.39, (1.72916, 54.7)),
        (-25.286, 0.1, None),
        (27.72, 2.26, (1.48749, 70.4)),  # 15
        (-14.911, 0.8, (1.84666, 23.8)),
        (-29.157, 0.24, None),
        (0.0, d18, None),  # 18: stop
        (14.325, 1.41, (1.497, 81.6)),
        (77.357, 0.1, None),  # 20
        (6.966, 2.36, (1.618, 63.4)),
        (42.189, 0.9, (1.54814, 45.8)),
        (4.992, 4.27, None),
        (31.994, 1.67, (1.7495, 35)),
        (-18.686, 0.59, None),  # 25
        (-9.728, 0.8, (1.72342, 38)),
        (14.85, 0.2, None),
        (10.986, 2.27, (1.48749, 70.4)),
        (-21.759, 6.37, None),
        (0.0, 0.55, (1.51633, 64.1)),  # 30
        (0.0, 2.02, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d33, None),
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
