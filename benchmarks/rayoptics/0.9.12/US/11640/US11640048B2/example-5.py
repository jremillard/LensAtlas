"""US11640048B2/example-5: zoom lens, 13 elements, 56.67 to 242.49 mm, f/4.31 to 7.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d6, d12, d17, d19, d22
    1: (56.67, 4.31, 13.55, 3.01, 26.07, 20.2, 13.25, 7.84, 13.85),
    2: (105.86, 5.34, 7.35, 32.98, 20.47, 15.18, 8.34, 9.56, 27.67),
    3: (242.49, 7.1, 3.22, 58.01, 2.97, 11.48, 1.49, 13.67, 51.61),
}


def rows(d3, d6, d12, d17, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.985, 1.65, (1.83481, 42.7)),  # 1
        (39.045, 5.95, (1.497, 81.5)),
        (-279.156, d3, None),
        (-76.959, 0.99, (1.804, 46.5)),
        (18.668, 2.91, (1.90366, 31.3)),  # 5
        (53.245, d6, None),
        (109.956, 1.0, (2.001, 29.1)),
        (24.844, 3.71, (1.48749, 70.2)),
        (-123.942, 0.19, None),
        (32.736, 2.73, (1.80518, 25.4)),  # 10
        (1295.532, 7.07, None),
        (0.0, d12, None),  # 12: stop
        (129.135, 1.0, (2.00069, 25.5)),
        (27.579, 4.7, (1.51823, 58.9)),
        (-33.552, 0.2, None),  # 15
        (29.417, 2.67, (1.58913, 61.1)),
        (150.654, d17, None),
        (51.89, 1.0, (1.618, 63.4)),
        (19.334, d19, None),
        (-34.679, 1.0, (1.6779, 55.3)),  # 20
        (27.642, 8.66, (1.84666, 23.8)),
        (311.069, d22, None),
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
