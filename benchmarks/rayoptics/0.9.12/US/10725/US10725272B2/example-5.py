"""US10725272B2/example-5: zoom lens, 14 elements, 72.1 to 292 mm, f/4.7 to 6.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d24
    1: (72.1, 4.7, 11.31, 3.001, 33.373, 11.187, 39.608857),
    2: (100.0, 4.63, 8.04, 26.619, 28.524, 12.162, 38.519166),
    3: (292.0, 6.53, 2.75, 53.461, 2.0, 17.1, 66.606601),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.0, 5.6, (1.5168, 63.88)),  # 1
        (-517.385, 0.2, None),
        (123.0815, 1.7, (1.62004, 36.4)),
        (39.0, 7.8, (1.5168, 63.88)),
        (324.1762, d5, None),  # 5
        (-110.0, 1.3, (1.6968, 55.52)),
        (21.2201, 3.957, (1.84666, 23.8)),
        (73.0429, 1.848, None),
        (-75.3714, 1.2, (1.85026, 32.35)),
        (106.1768, d10, None),  # 10
        (148.9696, 3.374, (1.58913, 61.22)),
        (-56.4978, d12, None),
        (28.2564, 5.746, (1.497, 81.73)),
        (-48.4258, 1.2, (1.84666, 23.8)),
        (-580.3411, 2.897, None),  # 15
        (0.0, 23.051, None),  # 16: stop
        (-77.0, 3.951, (1.72825, 28.38)),
        (-14.4874, 1.0, (1.67003, 47.14)),
        (29.3362, 2.5, None),
        (29.8903, 5.51, (1.62004, 36.4)),  # 20
        (-17.4201, 1.0, (1.84666, 23.8)),
        (-35.2773, 7.314, None),
        (-22.7541, 1.0, (1.7725, 49.62)),
        (-46.273, d24, None),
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
