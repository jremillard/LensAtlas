"""US10338360B2/table-19: zoom lens, 16 elements, 55.555 to 291.199 mm, f/4.12 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d13, d19, d25, d29
    1: (55.555, 4.12, 14.8, 2.427, 33.497, 12.239, 3.963, 52.002222),
    2: (100.445, 4.77, 8.0, 37.118, 24.699, 7.965, 3.418, 65.619447),
    3: (291.199, 5.85, 2.7, 76.164, 3.061, 13.63, 4.254, 80.767634),
}


def rows(d7, d13, d19, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.019, 5.94, (1.51633, 64.14)),  # 1
        (759.176, 0.2, None),
        (96.073, 5.9, (1.497, 81.55)),
        (263.439, 0.834, None),
        (265.947, 1.7, (1.7859, 44.2)),  # 5
        (51.281, 8.27, (1.48749, 70.24)),
        (2486.975, d7, None),
        (-609.467, 1.2, (1.7725, 49.6)),
        (20.053, 2.96, (1.84666, 23.78)),
        (58.046, 3.0, None),  # 10
        (-48.533, 2.9, (1.80518, 25.43)),
        (-23.544, 1.1, (1.9165, 31.6)),
        (-1119.01, d13, None),
        (84.036, 3.22, (1.72916, 54.68)),
        (-81.719, 0.2, None),  # 15
        (35.226, 4.92, (1.497, 81.55)),
        (-46.205, 1.2, (1.8061, 33.27)),
        (116.068, 2.7, None),
        (0.0, d19, None),  # 19: stop
        (57.476, 1.1, (1.85026, 32.27)),  # 20
        (29.873, 1.242, None),
        (83.008, 4.54, (1.58913, 61.13)),
        (-72.432, 0.2, None),
        (26.999, 3.73, (1.58313, 59.37)),
        (-581.71, d25, None),  # 25
        (-163.715, 2.11, (1.78472, 25.68)),
        (-43.02, 2.028, None),
        (-40.554, 1.0, (1.6968, 55.53)),
        (28.413, d29, None),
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
