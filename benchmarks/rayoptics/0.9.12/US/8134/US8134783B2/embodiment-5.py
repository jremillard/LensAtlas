"""US8134783B2/embodiment-5: zoom lens, 19 elements, 10.63 to 160.48 mm, f/2.05 to 2.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15
    1: (10.63, 2.05, 25.2, 0.8, 52.91, 2.0),
    2: (25.62, 2.2, 11.04, 25.3, 25.24, 5.17),
    3: (160.48, 2.4, 1.78, 49.8, 5.29, 0.62),
}


def rows(d7, d12, d15):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1249.461, 2.4, (1.8466, 23.4)),  # 1
        (106.525, 10.6, (1.51633, 64.1)),
        (-277.435, 0.2, None),
        (132.704, 7.8, (1.60311, 60.6)),
        (-529.319, 0.2, None),  # 5
        (56.525, 6.9, (1.6779, 55.3)),
        (152.25, d7, None),
        (64.335, 1.0, (1.7725, 49.6)),
        (18.382, 6.01, None),
        (-23.952, 0.9, (1.7725, 49.6)),  # 10
        (17.007, 4.63, (1.84666, 23.8)),
        (144.295, d12, None),
        (-26.13, 0.9, (1.788, 47.4)),
        (36.326, 3.84, (1.84666, 23.8)),
        (-1354.707, d15, None),  # 15
        (0.0, 1.6, None),  # 16: stop
        (-1002.75, 4.6, (1.65844, 50.9)),
        (-26.453, 0.2, None),
        (213.896, 2.53, (1.48749, 70.2)),
        (-215.067, 0.2, None),  # 20
        (40.643, 6.76, (1.48749, 70.2)),
        (-28.446, 1.2, (1.834, 37.2)),
        (-2366.634, 35.0, None),
        (65.474, 4.96, (1.48749, 70.2)),
        (-64.304, 0.2, None),  # 25
        (-139.78, 1.2, (1.834, 37.2)),
        (50.625, 6.25, (1.48749, 70.2)),
        (-34.432, 0.2, None),
        (43.063, 7.05, (1.51742, 52.4)),
        (-28.766, 1.2, (1.804, 46.6)),  # 30
        (67.19, 0.2, None),
        (44.873, 3.72, (1.54814, 45.8)),
        (-993.699, 3.86, None),
        (0.0, 30.0, (1.60342, 38)),
        (0.0, 16.2, (1.51633, 64.1)),  # 35
        (0.0, 6.0, None),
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
