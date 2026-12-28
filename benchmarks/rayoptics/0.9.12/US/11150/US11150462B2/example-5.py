"""US11150462B2/example-5: zoom lens, 8 elements, 0.999 to 1.034 mm, f/3.04 to 3.15. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d8, d10, d18
    1: (0.999, 3.04, 73.4, 26.5, 0.032, 1.162, -0.000681),
    2: (1.034, 3.15, None, 8.7, 0.658, 0.536, -0.000652),
}


def rows(d8, d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.378, 1.88815),  # 1
        (1.373, 1.583, None),
        (-2.673, 0.463, 1.51825),
        (9.531, 2.338, 1.88815),
        (-4.189, 0.05, None),  # 5
        (4.059, 0.745, 1.48915),
        (-11.662, 0.285, None),
        (0.0, d8, None),  # 8: stop
        (3.272, 0.442, 1.80642),
        (2.339, d10, None),  # 10
        (3.579, 1.382, 1.77621),
        (-2.919, 0.488, 1.97189),
        (-13.679, 0.32, None),
        (0.0, 0.4, 1.515),
        (0.0, 0.5, None),  # 15
        (2.725, 1.43, 1.51825),
        (0.0, 0.58, 1.51825),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
