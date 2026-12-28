"""US10310241B2/table-49: zoom lens, 15 elements, 25.034 to 380 mm, f/4 to 4.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d13, d16, d31
    1: (25.034, 4.0, 13.1, 4.5, 117.197, 61.701, 16.49919),
    2: (100.0, 4.0, 3.1, 114.035, 16.314, 53.049, 16.499127),
    3: (380.0, 4.75, 0.8, 154.368, 26.113, 2.916, 16.499622),
}


def rows(d7, d13, d16, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (138.399, 10.386, (1.59522, 67.73)),  # 1
        (1728.931, 0.2, None),
        (367.501, 2.65, (1.788, 47.37)),
        (89.949, 13.16, (1.497, 81.55)),
        (627.536, 0.2, None),  # 5
        (131.406, 8.105, (1.43875, 94.94)),
        (327.171, d7, None),
        (-214.076, 2.0, (1.83481, 42.72)),
        (90.051, 1.231, None),
        (100.764, 5.606, (1.84666, 23.78)),  # 10
        (-485.371, 2.209, None),
        (-248.972, 2.0, (1.58267, 46.42)),
        (126.794, d13, None),
        (-103.184, 1.2, (1.6968, 55.46)),
        (23.318, 3.29, (1.85026, 32.27)),  # 15
        (52.303, d16, None),
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, 0.9, None),
        (0.0, 2.5, None),  # 19: stop
        (46.542, 4.834, (1.59522, 67.73)),  # 20
        (-58.878, 1.964, None),
        (45.58, 5.202, (1.43875, 94.94)),
        (-35.837, 1.8, (1.8044, 39.58)),
        (268.315, 40.0, None),
        (26.755, 1.8, (1.883, 40.76)),  # 25
        (15.507, 4.982, (1.48749, 70.24)),
        (20.474, 0.15, None),
        (47.144, 2.939, (1.84666, 23.78)),
        (146.953, 5.0, None),
        (0.0, 3.5, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
