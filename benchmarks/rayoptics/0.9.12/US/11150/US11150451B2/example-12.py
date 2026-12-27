"""US11150451B2/example-12: zoom lens, 14 elements, 51.25 to 243.75 mm, f/4.6 to 6.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22, d25
    1: (51.25, 4.6, 16.3, 2.1, 33.17, 4.527, 19.874, 14.639697),
    2: (150.0, 5.75, None, 38.221, 7.458, 11.69, 12.712, 35.312728),
    3: (243.75, 6.4, None, 52.544, 2.118, 22.401, 2.0, 50.252624),
}


def rows(d5, d11, d19, d22, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.21439, 3.473, (1.58913, 61.2)),  # 1
        (-1179.1406, 0.1, None),
        (222.26301, 2.0, (1.6727, 32.2)),
        (60.36065, 4.687, (1.5168, 63.9)),
        (-909.25899, d5, None),  # 5
        (53.20676, 3.338, (1.84666, 23.8)),
        (-102.10478, 0.1, None),
        (-204.74251, 1.0, (1.835, 43)),
        (38.40297, 2.777, None),
        (-37.01261, 1.0, (1.835, 43)),  # 10
        (2769.9227, d11, None),
        (0.0, 2.0, None),  # 12: stop
        (81.3932, 3.21, (1.58913, 61.2)),
        (-59.40915, 0.2, None),
        (27.88318, 5.036, (1.497, 81.7)),  # 15
        (-33.99594, 1.0, (1.834, 37.2)),
        (77.23226, 15.525, None),
        (-48.29093, 2.187, (1.7552, 27.6)),
        (-29.43837, d19, None),
        (40.77306, 3.352, (1.497, 81.7)),  # 20
        (-31.47364, 1.0, (1.835, 43)),
        (-93.41414, d22, None),
        (-26.11628, 3.423, (1.84666, 23.8)),
        (-15.43819, 1.0, (1.835, 43)),
        (1918.4248, d25, None),  # 25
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
