"""US9019621B2/data-3: zoom lens, 10 elements, 0.95 to 1.17 mm, f/5.41 to 5.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d8, d11, d15, d24
    1: (0.95, 5.41, 71.33, 0.7, 0.35, 0.15, 1.5, -0.071518),
    2: (1.08, 5.53, 53.095, 0.7, 0.35, 0.79, 0.86, -0.269557),
    3: (1.21, 5.4, 41.2, 0.7, 0.35, 1.49, 0.16, -0.569404),
    4: (1.17, 5.26, 41.725, 0.48, 0.57, 1.49, 0.16, -0.697948),
}


def rows(d6, d8, d11, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.36, (1.883, 40.76)),  # 1
        (1.219, 0.82, None),
        (0.0, 0.31, (1.514, 73.43)),
        (0.0, 1.07, None),
        (-3.199, 0.6, (1.51742, 52.43)),  # 5
        (-1.762, d6, None),
        (-1.5, 0.3, (1.51633, 64.14)),
        (-2.732, d8, None),
        (5.195, 0.9, (1.7725, 49.6)),
        (-2.09, 0.31, (1.92286, 18.9)),  # 10
        (-3.497, d11, None),
        (0.0, 0.03, None),  # 12: stop
        (0.0, 0.28, (1.48749, 70.23)),
        (1.2, 0.32, (1.5927, 35.31)),
        (1.783, d15, None),  # 15
        (2.734, 1.45, (1.48749, 70.23)),
        (44.661, 0.16, None),
        (2.074, 1.47, (1.48749, 70.23)),
        (-1.828, 0.4, (1.92286, 18.9)),
        (-4.725, 0.15, None),  # 20
        (0.0, 0.4, (1.523, 58.5)),
        (0.0, 0.5, None),
        (0.0, 1.6, (1.51633, 64.14)),
        (0.0, d24, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
