"""US9678412B2/example-6: zoom lens, 19 elements, 22.72 to 16.54 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10070.0
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d13, d15, d19, d28, d38
    1: (22.72, 2.5, 26.54, 6.64, 3.69, 22.61, 18.01, 16.52),
    2: (19.38, 2.5, 30.36, 13.7, 4.41, 14.83, 25.84, 8.69),
    3: (16.54, 2.5, 34.46, 18.4, 7.24, 7.29, 33.53, 1.01),
}


def rows(d13, d15, d19, d28, d38):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (74.19, 3.62, (1.7015, 41.15)),
        (34.36, 15.88, None),
        (268.64, 3.34, (1.6031, 60.69)),
        (32.56, 8.58, None),  # 5
        (55.23, 14.22, (1.6129, 36.96)),
        (-73.91, 0.78, None),
        (13540.96, 3.6, (1.8467, 23.78)),
        (43.63, 14.44, None),
        (164.09, 17.36, (1.4875, 70.44)),  # 10
        (-35.77, 4.2, None),
        (-100.0, 2.27, (1.6031, 60.69)),
        (61.58, d13, None),
        (-429.94, 2.07, (1.6031, 60.69)),
        (129.83, d15, None),  # 15
        (356.33, 4.51, (1.6727, 32.17)),
        (-86.4, 24.46, None),
        (57.92, 6.15, (1.6385, 55.45)),
        (-262.96, d19, None),
        (-92.64, 1.74, (1.618, 63.4)),  # 20
        (2816.66, 7.39, None),
        (67.95, 1.51, (1.6031, 60.69)),
        (30.78, 6.85, None),
        (-53.31, 1.47, (1.6031, 60.69)),
        (120.96, 1.07, None),  # 25
        (59.77, 4.96, (1.6129, 36.96)),
        (-60.37, 4.64, None),
        (0.0, d28, None),  # 28: stop
        (-119.78, 3.72, (1.497, 81.61)),
        (-39.88, 3.51, None),  # 30
        (-29.53, 1.87, (1.834, 37.35)),
        (-49.34, 7.64, None),
        (116.4, 7.46, (1.497, 81.61)),
        (-47.31, 0.2, None),
        (-175.91, 2.26, (1.834, 37.35)),  # 35
        (45.71, 2.61, None),
        (54.32, 8.95, (1.497, 81.61)),
        (-66.16, d38, None),
        (69.15, 5.03, (1.497, 81.61)),
        (-202.63, 10.66, None),  # 40
        (0.0, 70.0, (1.5168, 64.2)),
        (0.0, 5.0, None),
        (0.0, 3.0, (1.4875, 70.44)),
        (0.0, 0.5, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
