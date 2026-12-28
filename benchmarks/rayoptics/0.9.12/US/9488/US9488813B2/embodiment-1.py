"""US9488813B2/embodiment-1: zoom lens, 17 elements, 1.001 to 2.718 mm, f/4.19 to 4.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d18, d24, d26, d29
    1: (1.0006, 4.1872, 16.782, 0.0164, 0.0716, 0.0576, 0.098, 0.0405, 0.437, 0.184758),
    2: (1.6494, 4.16482, 10.2455, 0.4616, 0.119, 0.0139, 0.0958, 0.1252, 0.2051, 0.493113),
    3: (2.7179, 4.18341, 6.2157, 0.7732, 0.0209, 0.0139, 0.1373, 0.2984, 0.0209, 0.617185),
}


def rows(d5, d11, d16, d18, d24, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.8404, 0.0251, (1.85026, 32.3)),  # 1
        (1.1555, 0.0553, (1.497, 81.6)),
        (4.9388, 0.0014, None),
        (0.8369, 0.0729, (1.497, 81.6)),
        (4.0735, d5, None),  # 5
        (1.6082, 0.0167, (1.62041, 60.3)),
        (0.5549, 0.0465, None),
        (-0.8534, 0.0167, (1.62041, 60.3)),
        (1.0788, 0.0276, (1.92286, 20.9)),
        (5.7749, 0.0238, None),  # 10
        (0.0, d11, None),  # 11: stop
        (1.1725, 0.0418, (1.8042, 46.5)),
        (-1.5163, 0.0014, None),
        (0.4134, 0.0813, (1.5168, 64.2)),
        (-0.682, 0.0167, (2.001, 29.1)),  # 15
        (3.3253, d16, None),
        (1.4663, 0.0153, (1.48749, 70.4)),
        (0.4792, d18, None),
        (-51.4105, 0.0662, (1.92286, 20.9)),
        (-0.3072, 0.0153, (1.76182, 26.6)),  # 20
        (0.6349, 0.0188, None),
        (2.8344, 0.0139, (1.92286, 20.9)),
        (0.5738, 0.0618, (1.744, 44.8)),
        (-1.3271, d24, None),
        (0.7575, 0.0749, (1.59349, 67)),  # 25
        (-1.1096, d26, None),
        (-1.323, 0.0181, (1.816, 46.7)),
        (0.4558, 0.0568, (1.84666, 23.8)),
        (1.1053, d29, None),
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
