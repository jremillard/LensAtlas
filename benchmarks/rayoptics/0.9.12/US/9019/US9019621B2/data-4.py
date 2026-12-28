"""US9019621B2/data-4: zoom lens, 10 elements, 0.94 to 1.21 mm, f/5.41 to 5.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d6, d11, d15, d24
    1: (0.94, 5.41, 71.34, 0.53, 0.4, 0.15, 1.72, -0.073113),
    2: (1.09, 5.56, 51.32, 0.53, 0.4, 0.9, 0.98, -0.286823),
    3: (1.23, 5.4, 38.77, 0.53, 0.4, 1.72, 0.16, -0.630184),
    4: (1.21, 5.35, 38.785, 0.58, 0.35, 1.72, 0.16, -0.670811),
}


def rows(d4, d6, d11, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.36, (1.883, 40.76)),  # 1
        (1.088, 0.82, None),
        (0.0, 0.31, (1.514, 74)),
        (0.0, d4, None),
        (-3.668, 0.6, (1.51742, 52.43)),  # 5
        (-1.774, d6, None),
        (-1.496, 1.0, (1.51633, 64.14)),
        (-2.261, 0.25, None),
        (8.267, 0.9, (1.7725, 49.6)),
        (-2.222, 0.31, (1.92286, 18.9)),  # 10
        (-3.851, d11, None),
        (0.0, 0.03, None),  # 12: stop
        (0.0, 0.28, (1.48749, 70.23)),
        (1.1, 0.32, (1.5927, 35.31)),
        (1.755, d15, None),  # 15
        (2.669, 1.45, (1.48749, 70.23)),
        (-17.036, 0.16, None),
        (2.312, 1.47, (1.48749, 70.23)),
        (-2.147, 0.4, (1.92286, 18.9)),
        (-9.061, 0.17, None),  # 20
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
