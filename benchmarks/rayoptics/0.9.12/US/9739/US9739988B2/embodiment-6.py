"""US9739988B2/embodiment-6: zoom lens, 23 elements, 8 to 160 mm, f/1.9 to 2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d11, d18, d23, d27
    1: (8.0, 1.9, 34.51, 0.8, 57.77, 10.1, 0.96),
    2: (35.77, 1.89, 8.74, 38.42, 8.55, 13.92, 8.74),
    3: (160.0, 2.74, 1.97, 53.06, 9.41, 1.45, 5.7),
}


def rows(d11, d18, d23, d27):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-190.12, 2.3, (1.801, 35)),  # 1
        (462.695, 3.94, None),
        (-959.747, 2.3, (1.801, 35)),
        (91.054, 17.39, (1.497, 81.5)),
        (-127.266, 0.4, None),  # 5
        (184.326, 8.04, (1.43387, 95.1)),
        (-323.399, 6.9, None),
        (116.975, 11.0, (1.618, 63.3)),
        (-225.193, 0.15, None),
        (63.153, 5.48, (1.7725, 49.6)),  # 10
        (114.604, d11, None),
        (50.1, 0.9, (1.883, 40.8)),
        (14.895, 6.98, None),
        (-102.336, 8.24, (1.80809, 22.8)),
        (-14.817, 0.7, (1.883, 40.8)),  # 15
        (59.724, 0.2, None),
        (25.261, 2.94, (1.6668, 33)),
        (49.419, d18, None),
        (-391.926, 0.75, (1.7725, 49.6)),
        (33.745, 2.92, (1.69895, 30.1)),  # 20
        (-777.664, 2.75, None),
        (-26.308, 0.75, (1.7725, 49.6)),
        (-76.578, d23, None),
        (-91.16, 3.34, (1.63854, 55.4)),
        (-34.513, 0.15, None),  # 25
        (185.188, 1.6, (1.51633, 64.1)),
        (238.935, d27, None),
        (0.0, 1.3, None),  # 28: stop
        (57.697, 7.49, (1.51742, 52.4)),
        (-28.726, 0.9, (1.83481, 42.7)),  # 30
        (-69.744, 32.4, None),
        (78.157, 5.46, (1.497, 81.5)),
        (-51.198, 14.07, None),
        (-50.184, 1.4, (1.83403, 37.2)),
        (27.375, 5.52, (1.48749, 70.2)),  # 35
        (-132.597, 0.14, None),
        (55.26, 7.35, (1.50127, 56.5)),
        (-21.926, 1.4, (1.83481, 42.7)),
        (-59.639, 0.15, None),
        (55.783, 5.38, (1.50127, 56.5)),  # 40
        (-44.931, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.48, None),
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
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
