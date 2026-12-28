"""US9645367B2/table-19: zoom lens, 18 elements, 123.5 to 437 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d11, d18, d27, d34
    1: (123.5, 4.6, 9.7, 5.0, 45.297, 33.932, 27.656, 41.501336),
    2: (232.0, 5.3, 5.2, 70.129, 20.245, 24.195, 18.747, 60.149985),
    3: (437.0, 5.8, 2.8, 127.521, 3.0, 9.47, 1.6, 92.020591),
}


def rows(d6, d11, d18, d27, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (456.569, 2.9, (1.79952, 42.2)),  # 1
        (142.163, 0.3, None),
        (149.277, 9.323, (1.497, 81.6)),
        (-633.8, 0.1, None),
        (140.083, 8.804, (1.497, 81.6)),  # 5
        (-2038.146, d6, None),
        (138.728, 2.024, (1.7495, 35.3)),
        (76.688, 11.632, None),
        (720.104, 1.5, (1.618, 63.4)),
        (47.161, 3.592, (1.76182, 26.5)),  # 10
        (91.497, d11, None),
        (80.521, 4.571, (1.497, 81.6)),
        (-176.382, 3.952, None),
        (-61.974, 1.5, (1.7725, 49.6)),
        (-599.452, 0.1, None),  # 15
        (74.144, 3.355, (1.7495, 35.3)),
        (150.056, 3.5, None),
        (0.0, d18, None),  # 18: stop
        (2625.497, 1.5, (1.78472, 25.7)),
        (117.351, 1.309, None),  # 20
        (-4704.844, 4.666, (1.48749, 70.2)),
        (-54.858, 0.1, None),
        (152.559, 6.683, (1.62299, 58.2)),
        (-41.191, 1.4, (1.79952, 42.2)),
        (-248.043, 0.1, None),  # 25
        (68.815, 4.389, (1.58913, 61.2)),
        (-633.278, d27, None),
        (200.837, 1.5, (1.83481, 42.7)),
        (48.72, 2.698, None),
        (-313.694, 5.228, (1.69895, 30.1)),  # 30
        (-35.565, 1.5, (1.497, 81.6)),
        (-136.39, 16.57, None),
        (-45.567, 1.5, (1.816, 46.6)),
        (-167.314, d34, None),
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
