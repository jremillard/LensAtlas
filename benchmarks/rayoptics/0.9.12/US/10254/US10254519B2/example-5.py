"""US10254519B2/example-5: zoom lens, 17 elements, 110.01 to 165.27 mm, f/3.85 to 5.79. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d20, d26, d30
    1: (110.01, 3.85, 11.36, 30.204, 16.382, 38.527645),
    2: (165.27, 5.79, None, 2.79, 2.997, 79.336366),
}


def rows(d20, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 4.383, (1.67, 57.35)),  # 1
        (-120.3492, 0.2, None),
        (123.8392, 8.775, (1.603, 65.44)),
        (-57.5144, 1.0, (1.80518, 25.45)),
        (-2068.4328, 0.2, None),  # 5
        (59.4372, 5.265, (1.744, 44.81)),
        (346.5097, 3.227, None),
        (-73.6296, 1.0, (1.618, 63.34)),
        (58.0987, 2.119, None),
        (803.3224, 4.248, (1.84666, 23.78)),  # 10
        (-56.0849, 0.254, None),
        (-117.3915, 1.0, (1.804, 46.6)),
        (71.0633, 25.519, None),
        (206.0658, 6.366, (1.603, 65.44)),
        (-22.2088, 2.54, (1.85026, 32.35)),  # 15
        (-33.7361, 1.0, None),
        (0.0, 3.484, None),  # 17: stop
        (-38.6007, 3.316, (1.84666, 23.78)),
        (-23.0383, 1.0, (1.65844, 50.84)),
        (77.7892, d20, None),  # 20
        (70.166, 7.673, (1.59319, 67.9)),
        (-27.8116, 1.0, (1.62588, 35.72)),
        (-118.2774, 2.629, None),
        (89.1486, 10.125, (1.65844, 50.84)),
        (-41.4146, 1.0, (1.834, 37.18)),  # 25
        (-199.0265, d26, None),
        (29563.44, 5.025, (1.80518, 25.45)),
        (-60.0038, 3.335, None),
        (-49.7969, 1.0, (1.72342, 38.03)),
        (56.339, d30, None),  # 30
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
