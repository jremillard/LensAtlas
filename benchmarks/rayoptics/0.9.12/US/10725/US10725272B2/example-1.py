"""US10725272B2/example-1: zoom lens, 14 elements, 71.4 to 294 mm, f/4.17 to 6.38. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d25
    1: (71.4, 4.17, 11.42, 3.555, 26.61, 12.316, 38.517015),
    2: (105.0, 4.18, None, 24.79, 21.614, 13.381, 38.531828),
    3: (294.0, 6.38, None, 43.361, 2.0, 14.933, 73.706039),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.3688, 6.972, (1.5168, 63.88)),  # 1
        (-604.5951, 0.499, None),
        (88.4675, 1.5, (1.62004, 36.4)),
        (32.5526, 8.844, (1.5168, 63.88)),
        (149.4554, d5, None),  # 5
        (-453.8182, 1.0, (1.6968, 55.52)),
        (18.7304, 3.761, (1.80518, 25.45)),
        (40.0562, 3.501, None),
        (-33.7169, 1.0, (1.6968, 55.52)),
        (3769.5898, d10, None),  # 10
        (91.762, 4.268, (1.5168, 63.88)),
        (-46.5887, d12, None),
        (54.6217, 5.361, (1.48749, 70.31)),
        (-31.8367, 1.0, (1.85026, 32.35)),
        (829.9126, 0.2, None),  # 15
        (34.8197, 4.124, (1.48749, 70.31)),
        (-190.488, 1.633, None),
        (0.0, 27.478, None),  # 18: stop
        (316.7035, 2.575, (1.80518, 25.45)),
        (-37.0122, 1.0, (1.744, 44.81)),  # 20
        (28.1012, 3.267, None),
        (27.638, 3.921, (1.54814, 45.79)),
        (-54.2282, 2.418, None),
        (-22.464, 1.0, (1.7725, 49.62)),
        (-55.2971, d25, None),  # 25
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
