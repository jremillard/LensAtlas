"""US8223440B2/embodiment-1: zoom lens, 23 elements, 8.2 to 164 mm, f/1.8 to 2.73. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d12, d21, d24
    1: (8.2, 1.8, 33.85, 1.17, 55.34, 4.4),
    2: (16.4, 1.8, 18.54, 22.84, 30.57, 7.5),
    3: (33.29, 1.8, 9.38, 37.62, 13.32, 9.97),
    4: (109.33, 1.87, 2.88, 51.83, 2.39, 6.69),
    5: (164.0, 2.73, 1.92, 54.42, 4.78, 1.71),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    13: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d12, d21, d24):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-332.526, 1.8, (1.902, 25.1)),  # 1
        (524.636, 5.84, None),
        (-272.645, 1.8, (1.72047, 34.7)),
        (119.34, 0.12, None),
        (119.387, 13.93, (1.43875, 95)),  # 5
        (-118.75, 8.04, None),
        (1839.222, 5.81, (1.43875, 95)),
        (-156.962, 0.15, None),
        (129.687, 8.48, (1.5924, 68.3)),
        (-369.251, 0.15, None),  # 10
        (62.991, 8.08, (1.7725, 49.6)),
        (163.572, d12, None),
        (228.519, 0.7, (1.883, 40.8)),
        (16.139, 5.93, None),
        (-162.36, 6.59, (1.80518, 25.4)),  # 15
        (-15.005, 0.7, (1.755, 52.3)),
        (27.315, 0.68, None),
        (22.172, 5.61, (1.60342, 38)),
        (-39.636, 0.88, None),
        (-24.853, 0.7, (1.83481, 42.7)),  # 20
        (-134.693, d21, None),
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),
        (-2634.956, d24, None),
        (0.0, 1.3, None),  # 25: stop
        (363.155, 4.88, (1.65844, 50.9)),
        (-34.292, 0.15, None),
        (78.344, 3.2, (1.51823, 58.9)),
        (-1293.355, 0.15, None),
        (79.771, 7.0, (1.51633, 64.1)),  # 30
        (-31.873, 1.8, (1.834, 37.2)),
        (-345.747, 35.2, None),
        (52.089, 5.88, (1.48749, 70.2)),
        (-49.909, 1.67, None),
        (-88.953, 1.8, (1.83481, 42.7)),  # 35
        (28.616, 6.25, (1.51742, 52.4)),
        (-108.754, 3.17, None),
        (89.432, 6.93, (1.48749, 70.2)),
        (-29.788, 1.8, (1.834, 37.2)),
        (-123.485, 0.18, None),  # 40
        (53.971, 4.9, (1.51633, 64.1)),
        (-82.923, 4.5, None),
        (0.0, 30.0, (1.60342, 38)),
        (0.0, 16.2, (1.51633, 64.2)),
        (0.0, 7.5, None),  # 45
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
