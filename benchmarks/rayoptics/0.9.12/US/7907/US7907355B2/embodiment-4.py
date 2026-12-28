"""US7907355B2/embodiment-4: zoom lens, 28 elements, 7.5 to 120 mm, f/2.5 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d22, d32, d35, d57
    1: (7.5, 2.5, 36.25, 0.65, 51.23, 5.01, 7.516421),
    2: (30.0, 2.5, 10.39, 35.02, 11.07, 10.8, 7.521177),
    3: (120.0, 4.7, 2.62, 49.56, 6.43, 0.91, 7.538943),
}


def rows(d22, d32, d35, d57):
    """Surfaces 1 to 57: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (144.917, 2.15, (1.72916, 54.7)),  # 1
        (38.198, 16.45, None),
        (-119.059, 1.85, (1.7725, 49.5)),
        (91.948, 0.15, None),
        (68.573, 8.09, (1.92286, 18.9)),  # 5
        (4302.8, 2.9, None),
        (-596.23, 5.53, (1.51742, 52.4)),
        (-92.067, 7.38, None),
        (-131.349, 10.07, (1.48749, 70.2)),
        (-35.656, 1.6, (1.7552, 27.5)),  # 10
        (-53.175, 2.96, None),
        (0.0, 2.5, (1.51633, 64.1)),
        (0.0, 5.8, (1.4165, 52.2)),
        (0.0, 2.5, (1.51633, 64.1)),
        (0.0, 7.11, None),  # 15
        (-192.114, 1.6, (1.71736, 29.5)),
        (52.816, 8.65, (1.497, 81.5)),
        (-152.185, 0.15, None),
        (90.067, 6.88, (1.60311, 60.6)),
        (-138.543, 0.15, None),  # 20
        (59.94, 5.35, (1.60311, 60.6)),
        (611.753, d22, None),
        (98.729, 1.0, (1.83481, 42.7)),
        (15.324, 3.28, None),
        (-38.335, 0.75, (1.83481, 42.7)),  # 25
        (70.246, 1.51, None),
        (36.479, 3.88, (1.7552, 27.5)),
        (-21.437, 0.06, None),
        (-21.266, 0.75, (1.83481, 42.7)),
        (30.678, 2.29, None),  # 30
        (33.527, 1.76, (1.71736, 29.5)),
        (1268.673, d32, None),
        (-30.664, 0.75, (1.757, 47.8)),
        (50.523, 2.35, (1.84666, 23.8)),
        (-422.602, d35, None),  # 35
        (0.0, 1.5, None),  # 36: stop
        (64.652, 5.74, (1.51633, 64.1)),
        (-45.207, 0.2, None),
        (6128.545, 1.0, (1.834, 37.2)),
        (41.257, 6.98, (1.50127, 56.5)),  # 40
        (-49.211, 0.2, None),
        (66.545, 8.62, (1.50127, 56.5)),
        (-27.715, 1.0, (1.834, 37.2)),
        (-178.317, 0.13, None),
        (31.915, 5.12, (1.48749, 70.2)),  # 45
        (168.46, 29.05, None),
        (108.388, 0.8, (1.83481, 42.7)),
        (17.619, 6.67, (1.54814, 45.8)),
        (-30.067, 2.09, None),
        (-28.191, 2.21, (1.497, 81.5)),  # 50
        (-19.798, 0.8, (1.83481, 42.7)),
        (-71.571, 2.43, None),
        (107.19, 3.06, (1.54814, 45.8)),
        (-41.438, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 55
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, d57, None),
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
    # From surface 54, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[53:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
