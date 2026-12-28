"""US11640048B2/example-6: zoom lens, 13 elements, 100 to 349.99 mm, f/5.55 to 8.24. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d24
    1: (100.0, 5.55, 12.21, 6.48, 40.5, 10.05, 48.38),
    2: (160.0, 6.6, 7.7, 44.75, 26.5, 7.52, 62.56),
    3: (349.99, 8.24, 3.54, 102.77, 1.91, 7.05, 84.06),
}


def rows(d3, d7, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.899, 2.0, (1.8919, 37.1)),  # 1
        (54.867, 8.15, (1.497, 81.5)),
        (268.615, d3, None),
        (-82.783, 1.18, (1.804, 46.5)),
        (34.353, 0.37, None),  # 5
        (35.394, 2.78, (2.00069, 25.5)),
        (89.376, d7, None),
        (65.716, 3.88, (1.48749, 70.2)),
        (-78.4, 0.15, None),
        (35.993, 5.75, (1.48749, 70.2)),  # 10
        (-48.034, 1.2, (1.90525, 35)),
        (107.202, 4.22, None),
        (0.0, d13, None),  # 13: stop
        (52.41, 1.2, (1.8515, 40.8)),
        (28.281, 5.71, (1.53172, 48.8)),  # 15
        (-50.911, 15.01, None),
        (77.821, 1.6, (1.84666, 23.8)),
        (133.09, 3.06, None),
        (-67.742, 2.25, (1.71736, 29.5)),
        (-31.675, 0.97, None),  # 20
        (-35.495, 1.19, (1.7725, 49.6)),
        (-277.702, 6.23, None),
        (-24.949, 1.2, (1.7725, 49.6)),
        (-145.477, d24, None),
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
