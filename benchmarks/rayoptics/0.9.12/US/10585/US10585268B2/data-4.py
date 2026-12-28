"""US10585268B2/data-4: zoom lens, 15 elements, 71.92 to 292.27 mm, f/4 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d20, d23, d27
    1: (71.92, 4.0, 16.74, 8.25, 35.11, 15.61, 9.55, 40.15, 8.32),
    2: (131.6, 4.79, 9.34, 45.22, 24.12, 12.05, 7.89, 8.16, 56.52),
    3: (292.27, 5.83, 4.23, 78.57, 1.74, 18.77, 2.12, 16.21, 69.89),
}


def rows(d3, d8, d14, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.673, 2.1, (1.9165, 31.6)),  # 1
        (54.604, 8.0, (1.497, 81.5)),
        (-950.683, d3, None),
        (-120.693, 1.6, (1.816, 46.6)),
        (134.231, 2.02, None),  # 5
        (-72.556, 1.6, (1.883, 40.8)),
        (44.763, 4.2, (1.84666, 23.8)),
        (-184.596, d8, None),
        (0.0, 0.98, None),  # 9: stop
        (120.5, 3.0, (1.883, 40.8)),  # 10
        (-112.138, 0.15, None),
        (45.495, 5.5, (1.497, 81.5)),
        (-72.512, 1.25, (2.001, 29.1)),
        (404.349, d14, None),
        (57.791, 1.3, (2.001, 29.1)),  # 15
        (30.842, 3.0, None),
        (162.567, 2.7, (1.7725, 49.6)),
        (-287.655, 0.15, None),
        (32.412, 5.5, (1.48749, 70.2)),
        (-67.048, d20, None),  # 20
        (-107.987, 3.0, (1.72047, 34.7)),
        (-34.786, 1.15, (1.53775, 74.7)),
        (29.728, d23, None),
        (400.072, 3.0, (1.7725, 49.6)),
        (-700.306, 1.5, None),  # 25
        (-159.978, 2.0, (1.43875, 94.9)),
        (160.041, d27, None),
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
