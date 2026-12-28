"""US8223440B2/embodiment-3: zoom lens, 24 elements, 7 to 140 mm, f/1.9 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d14, d23, d26
    1: (7.0, 1.9, 38.16, 0.96, 40.45, 8.65),
    2: (17.5, 1.9, 17.45, 21.96, 15.87, 12.24),
    3: (35.0, 1.9, 8.93, 31.72, 5.2, 13.15),
    4: (63.0, 1.9, 4.99, 37.19, 2.0, 10.88),
    5: (140.0, 2.43, 2.25, 41.38, 7.23, 1.46),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    15: (-498.064, 8.91291e-06, 3.14859e-05, 1.8733e-06, -3.27331e-07, 9.07873e-10, -1.4537e-09, 4.4993e-10, -1.93067e-11, -8.01597e-13, 4.8491e-14),
}  # fmt: skip


def rows(d14, d23, d26):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-156.71, 2.0, (1.72047, 34.7)),  # 1
        (126.311, 3.19, None),
        (148.734, 5.82, (1.43875, 95)),
        (567.137, 0.4, None),
        (276.593, 2.0, (2.10446, 17.1)),  # 5
        (116.332, 0.0, None),
        (116.332, 16.37, (1.497, 81.5)),
        (-110.799, 8.99, None),
        (155.999, 5.15, (1.5924, 68.3)),
        (626.005, 0.15, None),  # 10
        (121.931, 10.16, (1.7, 48.1)),
        (-263.541, 0.15, None),
        (49.218, 6.2, (1.83481, 42.7)),
        (85.248, d14, None),
        (143.379, 1.0, (1.883, 40.8)),  # 15
        (14.99, 5.56, None),
        (-67.291, 7.22, (1.80809, 22.8)),
        (-12.199, 0.75, (1.883, 40.8)),
        (28.461, 0.6, None),
        (23.739, 5.13, (1.6398, 34.5)),  # 20
        (-36.481, 2.69, None),
        (-16.019, 0.75, (1.816, 46.6)),
        (-24.425, d23, None),
        (-20.647, 0.75, (1.755, 52.3)),
        (154.228, 2.93, (1.84649, 23.9)),  # 25
        (-78.885, d26, None),
        (0.0, 1.34, None),  # 27: stop
        (538.417, 4.44, (1.67003, 47.2)),
        (-31.174, 0.2, None),
        (62.452, 3.88, (1.50127, 56.5)),  # 30
        (-226.896, 0.15, None),
        (125.628, 5.71, (1.50127, 56.5)),
        (-29.646, 1.2, (1.883, 40.8)),
        (-1686.338, 46.64, None),
        (57.525, 7.01, (1.51633, 64.1)),  # 35
        (-38.749, 0.47, None),
        (-69.664, 1.4, (1.834, 37.2)),
        (20.495, 7.23, (1.48749, 70.2)),
        (227.801, 0.61, None),
        (37.446, 5.48, (1.50127, 56.5)),  # 40
        (-38.416, 1.4, (1.83481, 42.7)),
        (-103.245, 0.15, None),
        (40.048, 4.54, (1.51633, 64.1)),
        (-97.95, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 45
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 5.79, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 44, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[43:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
