"""US10338360B2/table-7: zoom lens, 14 elements, 56.5 to 291.179 mm, f/4.6 to 6.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26
    1: (56.5, 4.6, 14.5, 2.392, 42.965, 4.397, 52.004558),
    2: (131.898, 5.08, 6.0, 47.975, 22.371, 5.489, 57.717498),
    3: (291.179, 6.52, 2.8, 67.624, 3.0, 3.3, 81.935203),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.874, 5.94, (1.51633, 64.14)),  # 1
        (875.746, 0.15, None),
        (101.587, 1.7, (1.79952, 42.22)),
        (39.902, 8.27, (1.48749, 70.24)),
        (482.084, d5, None),  # 5
        (-439.858, 1.2, (1.79952, 42.22)),
        (20.096, 2.96, (1.84666, 23.78)),
        (68.596, 2.101, None),
        (-50.048, 1.1, (1.804, 46.58)),
        (970.828, d10, None),  # 10
        (62.983, 3.22, (1.72916, 54.68)),
        (-477.061, 0.2, None),
        (29.663, 4.92, (1.497, 81.55)),
        (-56.142, 1.2, (1.8061, 33.27)),
        (135.791, 2.7, None),  # 15
        (0.0, 10.22, None),  # 16: stop
        (59.144, 1.1, (1.8061, 33.27)),
        (25.469, 1.242, None),
        (112.437, 4.54, (1.58913, 61.13)),
        (-61.662, 0.2, None),  # 20
        (24.18, 3.73, (1.58313, 59.37)),
        (338.379, d22, None),
        (-376.821, 2.11, (1.78472, 25.68)),
        (-38.842, 1.993, None),
        (-34.136, 1.0, (1.7725, 49.6)),  # 25
        (32.904, d26, None),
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
