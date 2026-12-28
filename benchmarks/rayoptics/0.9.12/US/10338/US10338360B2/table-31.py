"""US10338360B2/table-31: zoom lens, 16 elements, 55.443 to 291.003 mm, f/4.2 to 6.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d19, d24, d27
    1: (55.443, 4.2, 14.9, 2.717, 35.162, 6.82, 20.558, 8.04, 39.137827),
    2: (101.06, 4.61, 8.0, 47.731, 22.807, 7.034, 13.178, 8.552, 46.008682),
    3: (291.003, 6.42, 2.7, 88.629, 3.255, 24.997, 3.973, 3.3, 60.481455),
}


def rows(d5, d11, d17, d19, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.81, 4.968, (1.618, 63.33)),  # 1
        (374.923, 0.506, None),
        (89.49, 1.7, (1.79952, 42.22)),
        (39.229, 8.27, (1.48749, 70.24)),
        (129.716, d5, None),  # 5
        (-108.797, 1.2, (1.804, 46.58)),
        (36.38, 3.142, (1.84666, 23.78)),
        (418.017, 2.208, None),
        (-52.941, 1.1, (1.79952, 42.22)),
        (66.015, 2.48, (1.84666, 23.78)),  # 10
        (181.695, d11, None),
        (67.996, 3.859, (1.603, 65.44)),
        (-138.171, 0.214, None),
        (62.542, 1.2, (1.90366, 31.31)),
        (32.964, 4.96, (1.53775, 74.7)),  # 15
        (-63.402, 2.7, None),
        (0.0, d17, None),  # 17: stop
        (-33.581, 1.1, (1.804, 46.58)),
        (-66.971, d19, None),
        (185.732, 3.54, (1.7432, 49.34)),  # 20
        (-45.898, 0.2, None),
        (38.513, 5.272, (1.497, 81.55)),
        (-45.292, 1.2, (1.9165, 31.6)),
        (-471.849, d24, None),
        (-99.089, 2.11, (1.84666, 23.78)),  # 25
        (-32.089, 1.0, (1.72916, 54.68)),
        (31.171, d27, None),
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
