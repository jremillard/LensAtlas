"""US8432464B2/example-3: zoom lens, 13 elements, 5.12 to 48.95 mm, f/3.9 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d19
    1: (5.12, 3.9, 40.725, 1.0, 15.11, 6.74, 3.97),
    2: (15.41, 5.98, None, 9.49, 6.61, 3.21, 7.59),
    3: (48.95, 6.8, None, 15.61, 0.5, 2.61, 8.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 5.04644e-06, 6.41121e-08, 1.4646e-09, 4.38213e-11),
    6: (0.0, -4.03123e-06, -3.70975e-08, 7.18165e-10, 5.94905e-11),
    7: (0.0, -2.30009e-05, -1.89066e-07, -2.83481e-12, 0.0),
    9: (-1.391, 6.24893e-04, -8.62204e-06, 5.61043e-07, 0.0),
    10: (0.0, -1.13346e-06, -6.89849e-06, 1.62345e-06, 0.0),
    14: (1.954, -4.17674e-04, -9.5542e-06, 2.86015e-07, 0.0),
    15: (20.082, 5.90407e-06, -6.3651e-06, 5.36924e-07, 0.0),
    17: (0.57, -2.75049e-04, 2.77954e-06, 3.64844e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.329, 0.5, (2.00069, 25.46)),  # 1
        (14.826, 2.6, None),
        (0.0, 12.0, (1.90366, 31.32)),
        (0.0, 0.21, None),
        (-449.056, 1.55, (1.7432, 49.34)),  # 5
        (-22.336, 0.2, None),
        (14.704, 2.87, (1.497, 81.54)),
        (-44.795, d8, None),
        (-8.069, 0.3, (1.902, 25.1)),
        (9.666, 0.5, None),  # 10
        (13.977, 2.16, (1.94595, 17.98)),
        (-7.846, 0.3, (1.883, 40.76)),
        (14.431, d13, None),
        (10.137, 1.59, (1.61881, 63.85)),
        (-55.149, 0.2, None),  # 15
        (0.0, d16, None),  # 16: stop
        (13.351, 3.35, (1.497, 81.54)),
        (-5.277, 0.3, (1.85026, 32.27)),
        (-8.601, d19, None),
        (-130.342, 0.3, (2.00069, 25.46)),  # 20
        (3.992, 2.56, (1.51633, 64.14)),
        (16.428, 5.2, None),
        (19.267, 0.3, (1.788, 47.37)),
        (9.139, 3.15, (2.00069, 25.46)),
        (-19.671, 0.2, None),  # 25
        (0.0, 0.5, (1.5488, 67)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.37, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
