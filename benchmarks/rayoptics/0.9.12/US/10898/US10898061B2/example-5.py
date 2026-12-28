"""US10898061B2/example-5: zoom lens, 8 elements, 1.37 to 1.75 mm, f/5.8 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d13, d18
    1: (1.37, 5.8, 74.4, 9.01, 1.583, 0.33, 0.040174),
    2: (1.75, 7.1, 43.8, 2.2, 0.115, 1.798, 0.039765),
}


def rows(d5, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.44, (1.883, 40.8)),  # 1
        (3.125, 0.592, None),
        (-2.063, 1.476, (1.883, 40.8)),
        (-3.4, 0.33, (1.7725, 49.6)),
        (-2.596, d5, None),  # 5
        (0.0, 0.088, None),  # 6: stop
        (1.497, 0.66, (1.883, 40.8)),
        (1.42, 0.411, None),
        (-3.05, 0.415, (1.804, 46.6)),
        (-1.74, 0.296, None),  # 10
        (-9.171, 0.554, (1.7725, 49.6)),
        (-1.659, 0.33, (1.95906, 17.5)),
        (-3.495, d13, None),
        (2.549, 0.496, (1.72916, 54.7)),
        (3.822, 1.149, None),  # 15
        (0.0, 0.7, (1.51407, 73.4)),
        (0.0, 0.25, (1.51, 63)),
        (0.0, d18, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
