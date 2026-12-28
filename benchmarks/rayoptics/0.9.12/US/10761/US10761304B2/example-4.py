"""US10761304B2/example-4: zoom lens, 16 elements, 72.1 to 292 mm, f/4.58 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d22, d30
    1: (72.1, 4.58, 16.76, 2.0, 41.838, 24.804, 2.0, 38.319517),
    2: (100.0, 4.77, 11.96, 25.714, 32.72, 23.298, 3.505, 41.323103),
    3: (292.0, 5.88, 4.14, 72.838, 2.0, 24.804, 2.0, 62.319627),
}


def rows(d5, d12, d18, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (397.7403, 3.807, (1.48749, 70.31)),  # 1
        (-541.2704, 0.2, None),
        (98.5962, 1.7, (1.6727, 32.19)),
        (64.4142, 7.53, (1.497, 81.73)),
        (2167.3548, d5, None),  # 5
        (153.3759, 1.0, (1.8061, 40.97)),
        (35.8256, 8.557, None),
        (37.5306, 2.567, (1.84666, 23.8)),
        (55.0899, 4.528, None),
        (-64.5906, 1.0, (1.7, 48.11)),  # 10
        (45.3004, 3.006, (1.84666, 23.8)),
        (146.7719, d12, None),
        (120.3729, 3.847, (1.79952, 42.09)),
        (-66.6553, 0.2, None),
        (40.5542, 5.444, (1.497, 81.73)),  # 15
        (-51.5427, 1.0, (1.85026, 32.35)),
        (136.7432, 1.574, None),
        (0.0, d18, None),  # 18: stop
        (73.0072, 4.267, (1.5168, 63.88)),
        (-41.6199, 1.157, None),  # 20
        (-36.8096, 1.0, (1.801, 34.92)),
        (-63.5855, d22, None),
        (142.7978, 1.0, (1.90366, 31.27)),
        (39.2858, 5.972, None),
        (-32.2173, 2.394, (1.80518, 25.45)),  # 25
        (-25.4336, 17.643, None),
        (-22.2559, 1.0, (1.7725, 49.62)),
        (-60.4849, 0.2, None),
        (133.6379, 3.767, (1.69895, 30.13)),
        (-86.4148, d30, None),  # 30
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
