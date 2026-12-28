"""US10310241B2/table-33: zoom lens, 15 elements, 56 to 291.999 mm, f/4.6 to 6.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26, d28
    1: (56.0, 4.6, 14.8, 3.0, 36.367, 14.122, 2.544, 15.309, 37.60337),
    2: (123.12, 5.6, 6.6, 47.542, 19.174, 12.549, 3.685, 14.168, 56.372049),
    3: (291.999, 6.48, 2.8, 86.031, 2.5, 15.563, 1.913, 15.94, 70.041225),
}


def rows(d5, d10, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.014, 5.94, (1.48749, 70.24)),  # 1
        (915.456, 0.15, None),
        (121.231, 1.7, (1.7859, 44.2)),
        (47.604, 8.21, (1.48749, 70.24)),
        (748.965, d5, None),  # 5
        (-190.634, 0.9, (1.741, 52.64)),
        (23.71, 2.96, (1.84666, 23.78)),
        (47.887, 2.63, None),
        (-37.671, 0.8, (1.618, 63.33)),
        (-145.43, d10, None),  # 10
        (93.946, 3.22, (1.72916, 54.68)),
        (-101.424, 1.64, None),
        (33.772, 4.92, (1.59522, 67.73)),
        (-51.804, 1.1, (1.8061, 33.27)),
        (119.681, 2.851, None),  # 15
        (0.0, d16, None),  # 16: stop
        (63.455, 1.0, (1.834, 37.34)),
        (24.801, 3.719, None),
        (30.359, 4.392, (1.497, 81.55)),
        (-87.115, 0.51, None),  # 20
        (42.618, 2.92, (1.6968, 55.53)),
        (226.723, d22, None),
        (-126.233, 2.109, (1.76182, 26.52)),
        (-40.199, 2.0, None),
        (-36.365, 0.7, (1.6968, 55.53)),  # 25
        (37.591, d26, None),
        (51.84, 2.055, (1.51742, 52.43)),
        (87.69, d28, None),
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
