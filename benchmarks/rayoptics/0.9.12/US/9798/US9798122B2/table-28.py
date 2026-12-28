"""US9798122B2/table-28: zoom lens, 22 elements, 102 to 293.01 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d22, d39
    1: (102.0, 4.1, 12.0, 3.49, 21.73, 5.61, 48.7, 58.198665),
    2: (200.01, 4.1, 6.1, 44.72, 12.08, 14.44, 8.3, 58.158639),
    3: (293.01, 4.1, 4.1, 59.87, 3.0, 14.86, 1.8, 58.174051),
}


def rows(d7, d15, d20, d22, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (224.544, 2.5, (1.75213, 38)),  # 1
        (87.39, 9.11, (1.497, 81.6)),
        (529.927, 0.1, None),
        (95.97, 10.16, (1.43875, 95)),
        (-1238.975, 0.1, None),  # 5
        (129.694, 5.28, (1.59522, 67.7)),
        (299.998, d7, None),
        (662.168, 4.34, (1.8061, 33.3)),
        (-81.769, 2.0, (1.804, 46.6)),
        (51.675, 5.8, None),  # 10
        (-302.346, 2.0, (1.59522, 67.7)),
        (43.471, 5.5, (1.84666, 23.8)),
        (264.757, 3.47, None),
        (-58.403, 2.2, (1.788, 47.4)),
        (327.343, d15, None),  # 15
        (182.535, 4.08, (1.76548, 37.4)),
        (-130.951, 0.1, None),
        (168.605, 1.5, (1.84666, 23.8)),
        (54.119, 8.32, (1.618, 63.4)),
        (-90.589, d20, None),  # 20
        (-74.078, 1.8, (1.58145, 62)),
        (-156.244, d22, None),
        (37.107, 7.64, (1.53775, 74.7)),
        (-223.693, 0.74, None),
        (43.961, 5.0, (1.497, 81.6)),  # 25
        (139.771, 1.64, None),
        (-284.346, 2.0, (1.834, 37.2)),
        (41.973, 5.44, (1.56385, 41)),
        (6582.336, 0.21, None),
        (0.0, 2.44, None),  # 30: stop
        (-288.62, 4.5, (1.80518, 25.4)),
        (-35.191, 2.0, (1.834, 37.2)),
        (36.632, 3.56, None),
        (54.155, 5.26, (1.516, 59.3)),
        (-190.072, 26.95, None),  # 35
        (-25.727, 2.4, (1.83481, 42.7)),
        (-34.824, 0.1, None),
        (-1000.006, 3.5, (1.80022, 25.6)),
        (-120.432, d39, None),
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
