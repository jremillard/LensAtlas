"""US11681129B2/example-3: zoom lens, 9 elements, 3.48 to 8.52 mm, f/2.27 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (3.48, 2.27, 42.98, 11.18, 5.14),
    2: (6.0, 2.86, 28.38, 4.29, 8.46),
    3: (8.52, 3.5, 20.82, 1.48, 11.79),
}


def rows(d6, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.304, 0.55, (1.90366, 31.3)),  # 1
        (6.111, 2.28, None),
        (-33.148, 0.45, (1.6968, 55.5)),
        (8.48, 0.78, None),
        (9.979, 1.66, (1.92286, 18.9)),  # 5
        (63.083, d6, None),
        (0.0, 0.0, None),  # 7: stop
        (15.89, 1.6, (1.497, 81.5)),
        (-45.173, 0.1, None),
        (9.109, 1.2, (1.497, 81.5)),  # 10
        (51.568, 0.1, None),
        (5.915, 2.77, (1.497, 81.5)),
        (-9.222, 0.58, (1.59551, 39.2)),
        (4.334, 1.1, None),
        (8.808, 3.13, (1.65844, 50.9)),  # 15
        (-4.145, 1.08, (1.90366, 31.3)),
        (-10.176, d17, None),
        (0.0, 0.8, (1.52, 61.4)),
        (0.0, 0.36, None),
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
