"""US10310240B2/data-1: zoom lens, 12 elements, 3.86 to 30.73 mm, f/1.63 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d19, d21
    1: (3.86, 1.63, 61.2, 0.6, 48.61, 1.78, 2.46),
    2: (14.53, 2.51, 16.7, 26.32, 10.48, 4.7, 11.94),
    3: (30.73, 4.0, 8.04, 16.38, 1.8, 7.19, 28.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.321252, -2.43022e-05, -4.09554e-08, -6.57816e-10, -4.37261e-12),
    12: (0.0, 3.40354e-05, -3.53503e-08, -9.53608e-10, 0.0),
    17: (1.10167, -2.56689e-06, 5.35569e-08, -7.34329e-10, 7.10741e-12),
    20: (-52013.5, -1.16004e-04, 3.94426e-06, -3.02893e-07, 7.32199e-09),
    21: (0.0, 7.34718e-05, -2.89091e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.038, 2.26, (1.6968, 55.5)),  # 1
        (69.603, d2, None),
        (47.67, 1.3, (1.91082, 35.3)),
        (13.09, 7.61, None),
        (466.02, 0.95, (1.83481, 42.7)),  # 5
        (52.881, 3.19, None),
        (-34.709, 0.8, (1.59522, 67.7)),
        (26.743, 2.62, (1.95906, 17.5)),
        (124.179, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (12.28, 3.9, (1.55332, 71.7)),
        (-124.025, 4.16, None),
        (22.367, 0.5, (1.8061, 33.3)),
        (11.899, 1.17, None),
        (16.875, 0.5, (2.00069, 25.5)),  # 15
        (11.773, 4.78, (1.4971, 81.6)),
        (-24.562, 0.45, None),
        (10.407, 2.5, (1.59522, 67.7)),
        (27.247, d19, None),
        (-437.946, 0.5, (1.58313, 59.4)),  # 20
        (7.84, d21, None),
        (39.802, 1.89, (1.59522, 67.7)),
        (-20.199, 4.01, None),
        (0.0, 1.99, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 25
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
