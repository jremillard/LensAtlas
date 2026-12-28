"""US11448862B2/embodiment-6: zoom lens, 14 elements, 100.04 to 387.8 mm, f/5.77 to 8.24. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d5, d9, d14, d20, d23, d25, d27
    1: (100.04, 5.77, 12.2, 1.5, 17.91, 27.39, 25.74, 8.32, 24.16, 10.02),
    2: (198.04, 7.1, 6.23, 45.06, 19.3, 16.67, 13.16, 20.9, 15.38, 28.12),
    3: (387.8, 8.24, 3.19, 71.5, 2.97, 12.79, 0.62, 33.44, 1.48, 62.23),
}


def rows(d5, d9, d14, d20, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.618, 4.72, (1.43875, 94.7)),  # 1
        (1260.642, 0.1, None),
        (74.128, 1.7, (1.883, 40.8)),
        (50.653, 6.14, (1.43875, 94.7)),
        (322.719, d5, None),  # 5
        (0.0, 3.48, None),
        (-149.961, 1.15, (1.72916, 54.7)),
        (23.539, 2.61, (1.85883, 30)),
        (51.195, d9, None),
        (0.0, 0.27, None),  # 10: stop
        (45.951, 3.8, (1.497, 81.5)),
        (-41.869, 5.61, None),
        (-30.486, 0.8, (1.755, 52.3)),
        (-103.796, d14, None),
        (1385.106, 0.8, (1.98612, 16.5)),  # 15
        (71.115, 0.32, None),
        (103.26, 3.74, (1.51742, 52.2)),
        (-37.827, 0.15, None),
        (48.317, 2.4, (1.6727, 32.1)),
        (975.142, d20, None),  # 20
        (198.064, 1.0, (1.95375, 32.3)),
        (23.309, 2.35, (1.98612, 16.5)),
        (36.256, d23, None),
        (-139.52, 2.24, (1.6727, 32.1)),
        (-55.923, d25, None),  # 25
        (-47.418, 1.0, (1.497, 81.5)),
        (572.236, d27, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
