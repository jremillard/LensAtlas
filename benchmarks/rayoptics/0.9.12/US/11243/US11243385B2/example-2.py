"""US11243385B2/example-2: zoom lens, 20 elements, 103 to 490 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d25, d28, d30, d35
    1: (103.0, 4.6, 11.86, 7.56, 27.18, 12.74, 15.6, 15.53, 14.98, 19.04, 19.48),
    2: (225.0, 5.16, 5.49, 70.22, 20.78, 21.19, 7.14, 7.98, 22.53, 14.49, 30.43),
    3: (490.0, 7.2, 2.53, 97.56, 1.3, 26.16, 2.17, 2.3, 28.21, 2.5, 61.91),
}


def rows(d5, d10, d16, d18, d25, d28, d30, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (119.358, 7.73, (1.497, 81.54)),  # 1
        (1275.564, 0.2, None),
        (135.831, 2.7, (1.6134, 44.27)),
        (64.613, 10.4, (1.43875, 94.66)),
        (613.372, d5, None),  # 5
        (677.114, 1.5, (1.6968, 55.53)),
        (59.396, 4.31, None),
        (-57.692, 1.5, (1.497, 81.54)),
        (72.706, 3.01, (1.76182, 26.52)),
        (663.179, d10, None),  # 10
        (51.886, 6.54, (1.497, 81.54)),
        (-93.065, 0.2, None),
        (55.544, 5.65, (1.5927, 35.31)),
        (-76.962, 1.8, (1.95375, 32.32)),
        (93.608, 5.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-38.443, 1.1, (1.497, 81.54)),
        (-176.882, d18, None),
        (-332.898, 4.01, (1.68893, 31.07)),
        (-39.041, 0.2, None),  # 20
        (109.93, 4.88, (1.51823, 58.9)),
        (-35.252, 1.3, (2.0509, 26.94)),
        (-212.824, 0.2, None),
        (46.37, 3.41, (1.497, 81.54)),
        (0.0, d25, None),  # 25
        (119.406, 2.86, (1.64769, 33.79)),
        (-76.832, 1.2, (1.7725, 49.6)),
        (38.643, d28, None),
        (57.241, 5.79, (1.48749, 70.23)),
        (-74.354, d30, None),  # 30
        (-92.834, 1.4, (1.59282, 68.63)),
        (46.355, 4.59, None),
        (-64.622, 1.4, (1.497, 81.54)),
        (61.474, 4.87, (1.72047, 34.71)),
        (-208.837, d35, None),  # 35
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
