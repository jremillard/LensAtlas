"""US9645367B2/table-16: zoom lens, 17 elements, 153.7 to 439 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d15, d24, d31
    1: (153.7, 4.6, 7.8, 20.778, 49.195, 19.598, 25.807, 50.204252),
    2: (260.0, 5.2, 4.7, 75.934, 29.403, 14.052, 16.275, 65.283702),
    3: (439.0, 5.8, 2.8, 119.217, 16.66, 5.0, 1.6, 89.018702),
}


def rows(d5, d8, d15, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (255.245, 2.95, (1.8061, 40.9)),  # 1
        (113.275, 9.793, (1.497, 81.6)),
        (2531.658, 0.1, None),
        (136.873, 9.333, (1.497, 81.6)),
        (-1498.31, d5, None),  # 5
        (77.961, 5.016, (1.72825, 28.5)),
        (5708.122, 1.7, (1.7432, 49.3)),
        (50.273, d8, None),
        (50.203, 3.532, (1.497, 81.6)),
        (118.444, 6.578, None),  # 10
        (-77.768, 1.45, (1.7725, 49.6)),
        (99.137, 2.0, None),
        (60.096, 4.204, (1.72047, 34.7)),
        (92.196, 4.7, None),
        (0.0, d15, None),  # 15: stop
        (394.826, 1.741, (1.8, 29.9)),
        (73.088, 0.7, None),
        (101.742, 6.61, (1.48749, 70.2)),
        (-62.769, 0.3, None),
        (152.246, 7.212, (1.62299, 58.2)),  # 20
        (-41.067, 1.4, (1.79952, 42.2)),
        (-196.568, 6.292, None),
        (87.318, 5.604, (1.58913, 61.2)),
        (-101.994, d24, None),
        (453.753, 1.5, (1.83481, 42.7)),  # 25
        (56.304, 2.524, None),
        (-490.756, 5.766, (1.71736, 29.5)),
        (-37.096, 2.14, (1.497, 81.6)),
        (-102.188, 15.525, None),
        (-45.286, 1.4, (1.804, 46.6)),  # 30
        (-309.91, d31, None),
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
