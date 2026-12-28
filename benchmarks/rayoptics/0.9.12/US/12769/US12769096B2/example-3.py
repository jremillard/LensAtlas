"""US12769096B2/example-3: zoom lens, 20 elements, 73.63 to 194.38 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d22, d25, d32, d35
    1: (73.63, 4.1, 16.37, 2.0, 16.17, 5.0, 24.34, 8.06, 19.91, 38.72),
    2: (132.99, 4.1, 9.24, 14.23, 6.47, 2.47, 7.91, 24.49, 10.38, 48.25),
    3: (194.38, 4.1, 6.35, 21.71, 0.48, 0.99, 6.89, 25.51, 0.99, 57.64),
}


def rows(d5, d11, d15, d22, d25, d32, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.23, 6.69, (1.497, 81.5)),  # 1
        (1013.318, 0.15, None),
        (44.313, 1.7, (1.79636, 29.8)),
        (33.68, 10.06, (1.497, 81.5)),
        (201.714, d5, None),  # 5
        (357.291, 1.0, (1.65501, 58)),
        (29.849, 16.51, None),
        (-65.59, 1.0, (1.755, 52.3)),
        (56.827, 5.16, None),
        (64.192, 2.38, (1.81987, 22.3)),  # 10
        (419.824, d11, None),
        (130.103, 1.3, (2.00083, 27)),
        (53.142, 0.0, None),
        (53.142, 2.13, (1.80635, 25.2)),
        (99.166, d15, None),  # 15
        (152.07, 5.05, (1.6727, 32.1)),
        (-33.586, 1.2, (1.95375, 32.3)),
        (-76.082, 3.35, None),
        (0.0, 1.0, None),  # 19: stop
        (51.884, 1.0, (1.95375, 32.3)),  # 20
        (34.848, 6.05, (1.48749, 70.2)),
        (-138.135, d22, None),
        (-615.398, 1.0, (1.51742, 52.4)),
        (44.713, 5.92, (1.497, 81.5)),
        (-65.347, d25, None),  # 25
        (-83.43, 2.44, (1.92286, 20.9)),
        (-51.954, 0.15, None),
        (54.882, 5.11, (1.497, 81.5)),
        (-47.453, 1.4, (2.001, 29.1)),
        (31.636, 0.15, None),  # 30
        (31.905, 5.16, (1.95375, 32.3)),
        (-236.871, d32, None),
        (-84.678, 1.58, (1.89286, 20.4)),
        (-54.88, 1.0, (1.48749, 70.2)),
        (35.273, d35, None),  # 35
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
