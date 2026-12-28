"""US11846763B2/example-1: zoom lens, 24 elements, 30.5 to 585 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d39, d42
    1: (30.5, 4.0, 35.35, 1.2, 97.47, 5.35, 16.58, 2.69, 24.92, 13.37, 26.88),
    2: (300.0, 6.76, 4.12, 130.62, 12.22, 14.21, 7.72, 7.01, 43.53, 24.43, 66.6),
    3: (585.0, 8.0, 2.12, 149.77, 2.21, 19.89, 2.03, 2.69, 68.62, 23.01, 100.0),
}


def rows(d6, d17, d23, d26, d31, d34, d39, d42):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.8, None),  # 1
        (216.778, 4.0, (1.8061, 33.3)),
        (132.288, 11.3, (1.497, 81.5)),
        (-3138.961, 0.2, None),
        (131.079, 7.91, (1.497, 81.5)),  # 5
        (559.185, d6, None),
        (238.37, 2.4, (1.8919, 37.1)),
        (30.381, 10.55, None),
        (-155.284, 2.0, (1.8919, 37.1)),
        (82.883, 0.2, None),  # 10
        (68.878, 9.65, (1.84666, 23.8)),
        (-58.288, 0.2, None),
        (-65.948, 2.0, (1.8919, 37.1)),
        (99.32, 0.2, None),
        (63.239, 6.01, (1.72825, 28.5)),  # 15
        (-237.949, 2.04, (1.90366, 31.3)),
        (445.526, d17, None),
        (0.0, 1.5, None),  # 18: stop
        (45.567, 5.03, (1.78472, 25.7)),
        (-324.029, 0.2, None),  # 20
        (32.837, 6.32, (1.497, 81.5)),
        (-122.651, 1.45, (1.85478, 24.8)),
        (32.292, d23, None),
        (-97.276, 4.06, (1.60738, 56.8)),
        (-28.119, 1.35, (1.59522, 67.7)),  # 25
        (307.771, d26, None),
        (143.558, 4.16, (1.72, 46)),
        (-62.468, 0.2, None),
        (53.287, 6.14, (1.59522, 67.7)),
        (-44.734, 1.5, (1.90366, 31.3)),  # 30
        (-337.425, d31, None),
        (-88.97, 5.2, (1.84666, 23.8)),
        (-24.825, 1.3, (1.8061, 33.3)),
        (85.062, d34, None),
        (146.359, 1.6, (1.80518, 25.4)),  # 35
        (82.298, 5.34, (1.53172, 48.8)),
        (-86.332, 0.31, None),
        (256.759, 3.5, (1.51742, 52.2)),
        (-110.2, d39, None),
        (-63.946, 1.6, (1.88202, 37.2)),  # 40
        (50.834, 7.21, (1.74077, 27.8)),
        (-352.595, d42, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.13, None),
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
