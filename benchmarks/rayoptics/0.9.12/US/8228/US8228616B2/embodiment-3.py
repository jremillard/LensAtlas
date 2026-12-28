"""US8228616B2/embodiment-3: zoom lens, 17 elements, 4.23 to 6.09 mm, f/1.66 to 1.72. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d27, d32
    1: (4.23, 1.66, 35.62, 0.86, 47.18, 12.67, 6.01),
    2: (23.7, 2.34, 7.28, 34.22, 13.82, 8.76, 9.91),
    3: (84.49, 2.88, 2.05, 45.34, 2.7, 12.52, 6.16),
    4: (7.86, 1.81, 21.08, 16.43, 31.61, 11.11, 7.57),
    5: (45.58, 2.65, 3.8, 40.9, 7.15, 9.02, 9.66),
    6: (6.09, 1.72, 26.44, 10.65, 37.39, 11.75, 6.92),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (-10.0626, 0.0, 5.60683e-05, 0.0, 5.44198e-08, 0.0, 1.7048e-09, 0.0, 1.47104e-12, 0.0, 8.12086e-14),
    23: (2.75906, 2.12208e-05, 0.0, -1.94863e-06, 0.0, -2.10172e-09, 0.0, 2.24105e-10, 0.0, -1.06411e-12, 0.0),
    24: (-5.16339, -5.55811e-06, 0.0, -4.1086e-06, 0.0, 2.8862e-08, 0.0, -5.54895e-11, 0.0, 0.0, 0.0),
    28: (-0.149495, 0.0, 2.25754e-05, 0.0, -2.26712e-07, 0.0, 2.91457e-09, 0.0, 2.14405e-11, 0.0, 0.0),
    29: (-8.07409, 0.0, 3.33734e-05, 0.0, -2.26516e-07, 0.0, 3.29579e-09, 0.0, 2.2883e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (257.553, 3.2, (1.84666, 23.9)),  # 1
        (75.46, 1.8, None),
        (98.141, 7.87, (1.59319, 67.9)),
        (-517.013, 0.2, None),
        (57.573, 8.61, (1.497, 81.5)),  # 5
        (509.292, 0.2, None),
        (53.115, 4.55, (1.83481, 42.7)),
        (109.311, d8, None),
        (61.257, 1.15, (2.00069, 25.5)),
        (10.982, 3.73, None),  # 10
        (130.593, 1.0, (1.864, 40.6)),
        (30.364, 2.63, None),
        (-25.15, 0.85, (1.7725, 49.6)),
        (34.876, 0.93, None),
        (29.694, 3.1, (1.94595, 18)),  # 15
        (-57.648, d16, None),
        (0.0, 2.73, None),  # 17: stop
        (90.811, 0.8, (1.883, 40.8)),
        (16.089, 4.2, (1.84666, 23.9)),
        (-25.134, 0.14, None),  # 20
        (-22.223, 0.8, (2.0033, 28.3)),
        (67.969, 4.75, None),
        (45.853, 3.6, (1.58313, 59.4)),
        (-26.791, 0.2, None),
        (-256.997, 2.0, (1.48749, 70.2)),  # 25
        (-35.306, 0.8, (1.80518, 25.4)),
        (-289.904, d27, None),
        (29.98, 3.6, (1.58313, 59.4)),
        (-50.804, 0.2, None),
        (92.305, 0.9, (1.92286, 18.9)),  # 30
        (29.627, 3.5, (1.51633, 64.1)),
        (-38.608, d32, None),
        (0.0, 0.8, (1.5242, 60)),
        (0.0, 2.43, (1.544, 70)),
        (0.0, 1.5, None),  # 35
        (0.0, 20.0, (1.58913, 61.1)),
        (0.0, 0.5, (1.49831, 65.1)),
        (0.0, 0.5, None),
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
