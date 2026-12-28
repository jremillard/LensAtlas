"""US11287620B2/table-1: zoom lens, 22 elements, 72.08 to 291.3 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d17, d23, d33, d40, d42
    1: (72.08, 4.6, 16.7, 2.95, 21.941, 4.659, 25.146, 38.453, 0.998465),
    2: (135.0, 5.1, 8.9, 29.38, 13.751, 12.849, 16.957, 46.644, 0.995811),
    3: (291.3, 5.8, 4.2, 49.564, 2.0, 24.598, 5.208, 58.394, 1.002073),
}


def rows(d5, d17, d23, d33, d40, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.489, 4.05, (1.48749, 70.2)),  # 1
        (1346.163, 0.2, None),
        (84.45, 1.95, (1.738, 32.3)),
        (49.769, 9.02, (1.497, 81.6)),
        (1342.515, d5, None),  # 5
        (124.201, 4.0, (1.6516, 58.5)),
        (-186.275, 1.34, (1.53775, 74.7)),
        (362.228, 3.0, None),
        (-257.022, 1.0, (1.6516, 58.5)),
        (22.616, 1.4, None),  # 10
        (22.808, 2.6, (1.80518, 25.4)),
        (37.531, 16.46, None),
        (-154.978, 1.0, (1.95375, 32.3)),
        (96.03, 2.0, None),
        (-95.527, 1.2, (1.804, 46.5)),  # 15
        (37.706, 2.4, (1.8081, 22.8)),
        (251.929, d17, None),
        (0.0, 2.0, None),  # 18: stop
        (62.42, 3.93, (1.804, 46.5)),
        (-78.827, 0.2, None),  # 20
        (45.402, 5.26, (1.59522, 67.7)),
        (-41.935, 1.2, (2.00069, 25.5)),
        (-321.928, d23, None),
        (-93.217, 1.0, (1.90366, 31.3)),
        (99.821, 1.28, None),  # 25
        (66.813, 3.04, (1.5941, 60.5)),
        (-177.06, 0.2, None),
        (58.506, 3.0, (1.804, 46.5)),
        (-271.111, 2.0, None),
        (-315.044, 1.8, (1.80518, 25.4)),  # 30
        (-48.174, 1.2, None),
        (-45.134, 0.95, (1.7725, 49.6)),
        (45.832, d33, None),
        (92.685, 6.56, (1.60342, 38)),
        (-22.387, 1.2, (1.91082, 35.2)),  # 35
        (-58.706, 6.561, None),
        (-26.52, 1.15, (1.83481, 42.7)),
        (-100.411, 0.2, None),
        (346.562, 3.9, (1.64769, 33.8)),
        (-52.47, d40, None),  # 40
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d42, None),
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
