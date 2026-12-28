"""US11243385B2/example-4: zoom lens, 21 elements, 103 to 490 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d25, d28, d30, d35, d37
    1: (103.0, 4.6, 11.86, 7.2, 29.58, 16.91, 15.72, 15.04, 12.92, 17.1, 8.0, 15.0),
    2: (225.0, 5.19, 5.49, 67.9, 21.54, 24.64, 7.99, 8.88, 19.08, 11.9, 9.57, 26.67),
    3: (490.0, 7.2, 2.53, 97.2, 1.47, 29.58, 3.05, 2.3, 25.66, 2.5, 8.18, 57.53),
}


def rows(d5, d10, d16, d18, d25, d28, d30, d35, d37):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (125.303, 7.2, (1.497, 81.54)),  # 1
        (1349.97, 0.2, None),
        (143.597, 2.7, (1.6134, 44.27)),
        (67.44, 10.2, (1.43875, 94.66)),
        (869.861, d5, None),  # 5
        (556.896, 1.5, (1.6968, 55.53)),
        (62.809, 4.6, None),
        (-60.154, 1.5, (1.497, 81.54)),
        (75.026, 3.7, (1.76182, 26.52)),
        (458.373, d10, None),  # 10
        (53.374, 7.0, (1.497, 81.54)),
        (-98.961, 0.2, None),
        (51.693, 6.8, (1.5927, 35.31)),
        (-86.48, 1.8, (1.95375, 32.32)),
        (82.971, 5.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-38.202, 1.1, (1.497, 81.54)),
        (-265.191, d18, None),
        (-442.988, 3.9, (1.68893, 31.07)),
        (-39.189, 0.2, None),  # 20
        (100.464, 4.92, (1.51823, 58.9)),
        (-35.777, 1.3, (2.0509, 26.94)),
        (-270.993, 0.2, None),
        (43.733, 3.55, (1.497, 81.54)),
        (0.0, d25, None),  # 25
        (151.038, 2.8, (1.64769, 33.79)),
        (-75.263, 1.2, (1.7725, 49.6)),
        (40.103, d28, None),
        (55.823, 5.7, (1.48749, 70.23)),
        (-80.392, d30, None),  # 30
        (-181.512, 1.4, (1.59282, 68.63)),
        (51.923, 4.0, None),
        (-110.252, 1.4, (1.497, 81.54)),
        (57.588, 5.08, (1.72047, 34.71)),
        (-202.772, d35, None),  # 35
        (-52.955, 1.8, (1.53775, 74.7)),
        (-160.679, d37, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
