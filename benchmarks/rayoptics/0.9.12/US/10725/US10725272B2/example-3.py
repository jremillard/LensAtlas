"""US10725272B2/example-3: zoom lens, 14 elements, 71.4 to 294 mm, f/4.68 to 6.45. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d24
    1: (71.4, 4.68, 11.4, 3.0, 30.861, 9.676, 38.515758),
    2: (105.0, 4.76, 7.64, 27.909, 25.246, 12.274, 39.115874),
    3: (294.0, 6.45, 2.72, 54.414, 2.0, 16.047, 64.511185),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.0462, 5.776, (1.5168, 63.88)),  # 1
        (-660.6172, 0.468, None),
        (127.3802, 1.5, (1.62004, 36.4)),
        (39.1726, 7.903, (1.5168, 63.88)),
        (338.5447, d5, None),  # 5
        (-132.1891, 1.0, (1.6968, 55.52)),
        (19.2602, 4.667, (1.80518, 25.45)),
        (76.0183, 2.071, None),
        (-54.4201, 1.0, (1.801, 34.92)),
        (119.203, d10, None),  # 10
        (101.6158, 3.707, (1.5168, 63.88)),
        (-48.1136, d12, None),
        (32.8274, 5.339, (1.48749, 70.31)),
        (-36.1413, 1.0, (1.80518, 25.45)),
        (-208.8127, 1.719, None),  # 15
        (0.0, 20.897, None),  # 16: stop
        (-111.8106, 3.901, (1.66755, 41.87)),
        (-18.5066, 1.0, (1.58913, 61.22)),
        (35.2076, 2.0, None),
        (26.2172, 5.0, (1.48749, 70.31)),  # 20
        (-44.8232, 10.387, None),
        (-18.559, 1.0, (1.7725, 49.62)),
        (39.9065, 4.006, (1.60342, 38.03)),
        (-29.6411, d24, None),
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
