"""US9213173B2/table-16: zoom lens, 14 elements, 92.7 to 174.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d25
    1: (92.7, 4.6, 17.1, 77.71, 9.61, 21.81, 77.391812),
    2: (125.0, 4.6, 12.6, 37.8, 16.46, 14.95, 84.271398),
    3: (174.6, 4.6, 8.9, 6.5, 26.26, 5.16, 94.051264),
}


def rows(d6, d14, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-193.648, 2.0, (1.57099, 50.8)),  # 1
        (68.408, 6.07, None),
        (713.918, 2.0, (1.65412, 39.7)),
        (111.431, 0.2, None),
        (78.286, 6.15, (1.80518, 25.4)),  # 5
        (371.084, d6, None),
        (129.431, 2.0, (1.8, 29.9)),
        (52.718, 8.88, (1.60311, 60.7)),
        (-185.627, 3.99, None),
        (47.652, 7.5, (1.618, 63.4)),  # 10
        (134.624, 10.55, None),
        (64.505, 2.0, (1.7725, 49.6)),
        (26.895, 11.22, (1.497, 81.6)),
        (1101.864, d14, None),
        (-117.571, 4.11, (1.80518, 25.4)),  # 15
        (-43.018, 1.8, (1.60311, 60.7)),
        (81.085, 1.27, None),
        (-1247.411, 1.5, (1.51633, 64.1)),
        (68.875, 2.7, None),
        (0.0, d20, None),  # 20: stop
        (697.984, 3.74, (1.497, 81.6)),
        (-82.282, 0.1, None),
        (80.815, 11.5, (1.60738, 56.8)),
        (-45.83, 2.0, (1.66998, 39.3)),
        (177.985, d25, None),  # 25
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
