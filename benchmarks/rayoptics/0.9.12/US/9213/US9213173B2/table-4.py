"""US9213173B2/table-4: zoom lens, 14 elements, 82.4 to 156 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d26
    1: (82.4, 4.6, 19.0, 63.11, 4.98, 37.8, 101.70656),
    2: (105.0, 4.6, 14.9, 36.52, 11.73, 31.04, 108.472493),
    3: (156.0, 4.6, 10.1, 7.05, 25.98, 16.8, 122.706154),
}


def rows(d6, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.753, 2.5, (1.72916, 54.7)),  # 1
        (45.01, 10.0, None),
        (-405.844, 2.5, (1.62041, 60.3)),
        (138.488, 1.59, None),
        (60.732, 5.88, (1.80518, 25.4)),  # 5
        (96.533, d6, None),
        (229.041, 6.2, (1.804, 46.6)),
        (-65.056, 2.0, (1.80518, 25.5)),
        (-200.941, 0.1, None),
        (67.27, 4.5, (1.72916, 54.7)),  # 10
        (184.148, 0.32, None),
        (111.019, 2.0, (1.51742, 52.4)),
        (22.407, 11.3, (1.497, 81.6)),
        (108.055, d14, None),
        (0.0, 2.4, None),  # 15: stop
        (-81.228, 4.4, (1.8044, 39.6)),
        (-39.629, 2.0, (1.60311, 60.7)),
        (52.451, 1.5, None),
        (49.0, 4.0, (1.78472, 25.7)),
        (60.648, d20, None),  # 20
        (-217.12, 4.7, (1.497, 81.6)),
        (-54.83, 0.1, None),
        (78.887, 6.56, (1.48749, 70.2)),
        (-59.564, 0.22, None),
        (-58.995, 2.0, (1.8044, 39.6)),  # 25
        (-298.804, d26, None),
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
