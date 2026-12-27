"""US10254519B2/example-1: zoom lens, 20 elements, 110.63 to 166.41 mm, f/3.78 to 5.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d25, d32, d36
    1: (110.63, 3.78, 11.27, 27.546, 12.291, 38.788258),
    2: (166.41, 5.69, None, 3.958, 2.741, 71.922969),
}


def rows(d25, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 3.232, (1.7725, 49.62)),  # 1
        (-117.284, 0.615, None),
        (183.4691, 5.431, (1.603, 65.44)),
        (-49.0947, 1.0, (1.84666, 23.78)),
        (-781.7692, 0.2, None),  # 5
        (53.0162, 3.922, (1.7725, 49.62)),
        (241.4189, 3.0, None),
        (-74.2911, 1.0, (1.603, 65.44)),
        (59.8555, 1.791, None),
        (-2925.1885, 3.681, (1.84666, 23.78)),  # 10
        (-53.9778, 0.754, None),
        (-111.1262, 1.0, (1.71999, 50.27)),
        (63.084, 20.266, None),
        (0.0, 8.658, None),  # 14: stop
        (139.6294, 3.997, (1.58913, 61.22)),  # 15
        (-57.1874, 0.2, None),
        (108.0583, 4.171, (1.60311, 60.69)),
        (-55.6665, 1.0, (1.85026, 32.35)),
        (-100.8644, 2.003, None),
        (-301.4327, 1.0, (1.804, 46.6)),  # 20
        (20.9724, 4.749, (1.7552, 27.57)),
        (66.4034, 4.908, None),
        (-43.866, 2.28, (1.84666, 23.78)),
        (-40.8133, 1.0, (1.8061, 40.97)),
        (-765.3278, d25, None),  # 25
        (102.9356, 6.0, (1.6968, 55.52)),
        (-102.5453, 0.2, None),
        (85.7151, 9.0, (1.603, 65.44)),
        (-41.4295, 1.0, (1.84666, 23.78)),
        (-246.1076, 0.2, None),  # 30
        (119.0023, 4.065, (1.7495, 35.25)),
        (468.9658, d32, None),
        (192.6932, 7.78, (1.84666, 23.78)),
        (-58.8364, 1.817, None),
        (-52.9154, 1.0, (1.801, 34.92)),  # 35
        (40.535, d36, None),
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
