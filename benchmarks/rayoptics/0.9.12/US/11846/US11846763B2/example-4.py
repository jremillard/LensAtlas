"""US11846763B2/example-4: zoom lens, 26 elements, 30.5 to 585 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d42, d45
    1: (30.5, 4.0, 35.35, 1.2, 97.73, 5.55, 16.03, 2.63, 20.89, 2.15, 32.42),
    2: (302.0, 6.76, 4.1, 130.9, 16.4, 15.73, 5.85, 7.22, 32.28, 10.15, 77.43),
    3: (585.0, 8.0, 2.12, 147.97, 2.0, 19.58, 2.0, 3.89, 41.83, 36.77, 98.47),
}


def rows(d6, d17, d23, d26, d31, d34, d42, d45):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.8, None),  # 1
        (194.406, 4.0, (1.8061, 33.3)),
        (124.165, 11.36, (1.497, 81.5)),
        (6070.305, 0.2, None),
        (135.83, 8.19, (1.497, 81.5)),  # 5
        (665.019, d6, None),
        (268.674, 2.4, (1.8919, 37.1)),
        (30.253, 11.04, None),
        (-115.334, 2.0, (1.8919, 37.1)),
        (97.319, 0.2, None),  # 10
        (74.522, 9.85, (1.84666, 23.8)),
        (-53.753, 0.21, None),
        (-57.436, 2.0, (1.8515, 40.8)),
        (109.786, 0.21, None),
        (70.054, 6.01, (1.64769, 33.8)),  # 15
        (-181.773, 2.0, (1.90366, 31.3)),
        (-504.471, d17, None),
        (0.0, 1.5, None),  # 18: stop
        (43.992, 4.79, (1.78472, 25.7)),
        (-669.611, 0.2, None),  # 20
        (32.308, 6.08, (1.497, 81.5)),
        (-193.258, 1.45, (1.85478, 24.8)),
        (31.277, d23, None),
        (-95.631, 2.99, (1.651, 56.2)),
        (-38.121, 1.3, (1.59522, 67.7)),  # 25
        (247.918, d26, None),
        (126.296, 3.98, (1.72, 46)),
        (-68.604, 0.2, None),
        (50.825, 6.32, (1.59522, 67.7)),
        (-40.817, 1.5, (1.90366, 31.3)),  # 30
        (-226.26, d31, None),
        (-80.833, 5.2, (1.84666, 23.8)),
        (-22.584, 1.3, (1.8061, 33.3)),
        (68.959, d34, None),
        (148.711, 1.6, (1.80518, 25.4)),  # 35
        (89.855, 5.66, (1.53172, 48.8)),
        (-66.961, 0.2, None),
        (254.798, 3.5, (1.6935, 50.8)),
        (-111.81, 10.06, None),
        (-76.621, 1.6, (1.8919, 37.1)),  # 40
        (53.698, 3.33, (1.74077, 27.8)),
        (147.053, d42, None),
        (209.982, 1.6, (1.85883, 30)),
        (61.738, 4.47, (1.74077, 27.8)),
        (-401.314, d45, None),  # 45
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.13, None),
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
