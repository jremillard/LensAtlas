"""US10317654B2/table-2: zoom lens, 12 elements, 56.6 to 194 mm, f/4.12 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d21
    1: (56.6, 4.12, 14.25, 3.0, 34.644, 7.717, 39.020465),
    2: (135.0, 5.03, None, 31.28, 12.104, 12.876, 52.663784),
    3: (194.0, 5.86, None, 36.518, 1.5, 12.53, 65.842888),
}


def rows(d3, d8, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.095, 1.5, (1.80518, 25.45)),  # 1
        (41.791, 7.123, (1.58913, 61.22)),
        (-386.418, d3, None),
        (479.014, 3.954, (1.80518, 25.45)),
        (-32.519, 1.1, (1.72916, 54.61)),  # 5
        (59.138, 3.181, None),
        (-37.896, 1.1, (1.804, 46.6)),
        (743.156, d8, None),
        (114.932, 2.9, (1.49782, 82.57)),
        (-47.146, d10, None),  # 10
        (0.0, 0.1, None),  # 11: stop
        (32.029, 4.395, (1.603, 65.44)),
        (-34.3, 1.1, (1.80518, 25.45)),
        (-459.609, 15.385, None),
        (-63.416, 3.199, (1.85026, 32.35)),  # 15
        (-16.491, 1.1, (1.755, 52.34)),
        (44.329, 5.586, None),
        (92.872, 2.697, (1.71999, 50.26)),
        (-40.382, 8.116, None),
        (-22.0, 1.4, (1.801, 34.92)),  # 20
        (-35.076, d21, None),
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
