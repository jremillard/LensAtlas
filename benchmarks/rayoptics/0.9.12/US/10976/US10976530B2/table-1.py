"""US10976530B2/table-1: zoom lens, 23 elements, 103 to 388.525 mm, f/4.22 to 6.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d23, d29, d31, d35
    1: (103.0, 4.222, 11.852, 35.15, 47.907, 17.585, 10.429, 8.513, 42.0),
    2: (245.96, 6.034, 4.954, 78.282, 17.658, 14.019, 8.019, 10.923, 75.816),
    3: (388.525, 6.603, 3.134, 105.16, 2.978, 16.466, 4.818, 14.124, 88.049),
}


def rows(d6, d12, d23, d29, d31, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (368.1314, 2.0, (1.834, 37.34)),  # 1
        (133.4489, 0.02, (1.56732, 42.84)),
        (133.4489, 5.347, (1.497, 81.61)),
        (-1204.8193, 0.25, None),
        (142.1182, 5.404, (1.48749, 70.44)),  # 5
        (-588.8881, d6, None),
        (-364.0644, 1.3, (1.75859, 40.71)),
        (30.4459, 0.01, (1.56732, 42.84)),
        (30.4459, 3.9, (1.80518, 25.46)),
        (128.0739, 2.585, None),  # 10
        (-85.3484, 1.25, (1.64813, 59.1)),
        (308.6179, d12, None),
        (67.3877, 4.76, (1.497, 81.61)),
        (-67.3877, 0.48, None),
        (48.6976, 5.58, (1.48749, 70.44)),  # 15
        (-54.6296, 0.01, (1.56732, 42.84)),
        (-54.6296, 1.205, (1.91034, 34.96)),
        (2993.4569, 12.49, None),
        (-236.832, 1.01, (1.64627, 53.55)),
        (26.0845, 0.01, (1.56732, 42.84)),  # 20
        (26.0845, 2.92, (1.8061, 33.27)),
        (54.7403, 5.0, None),
        (0.0, d23, None),  # 23: stop
        (82.4222, 4.03, (1.51457, 58.39)),
        (-46.8823, 0.4, None),  # 25
        (45.2941, 4.81, (1.53299, 67.41)),
        (-40.4851, 0.01, (1.56732, 42.84)),
        (-40.4851, 1.1, (1.90222, 35.1)),
        (-520.4612, d29, None),
        (89.922, 1.0, (1.77841, 48.98)),  # 30
        (31.4119, d31, None),
        (-32.4576, 1.11, (1.49506, 69.88)),
        (39.7392, 0.01, (1.56732, 42.84)),
        (39.7392, 4.04, (1.65274, 33.01)),
        (-182.1743, d35, None),  # 35
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
