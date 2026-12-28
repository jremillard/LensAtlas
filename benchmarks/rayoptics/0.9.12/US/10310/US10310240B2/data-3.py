"""US10310240B2/data-3: zoom lens, 12 elements, 3.88 to 30.93 mm, f/1.65 to 4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d2, d9, d10, d19, d21
    1: (3.88, 1.65, 61.1, 0.6, 38.03, 12.0, 1.67, 3.12),
    2: (14.36, 2.59, 17.0, 26.31, 8.01, 4.27, 4.01, 12.84),
    3: (30.93, 4.0, 8.03, 17.7, 1.8, 1.0, 6.41, 28.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.308221, -2.27857e-05, -5.093e-08, -1.02497e-09, 4.89471e-13),
    12: (0.0, 4.44122e-05, -1.52107e-07, -1.69322e-10, 0.0),
    17: (2.11872, -2.09168e-05, 2.24321e-07, -2.91286e-09, 2.06505e-11),
    20: (1067.98, -1.56913e-04, 2.46927e-06, -7.24585e-08, 1.31505e-09),
    21: (0.0, -1.65143e-05, -4.5023e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d10, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.37, 2.25, (1.6968, 55.5)),  # 1
        (74.772, d2, None),
        (38.088, 1.3, (1.91082, 35.3)),
        (11.869, 7.81, None),
        (-463.501, 0.95, (1.83481, 42.7)),  # 5
        (60.932, 3.14, None),
        (-26.416, 0.8, (1.59522, 67.7)),
        (43.335, 2.28, (1.95906, 17.5)),
        (-196.227, d9, None),
        (0.0, d10, None),  # 10: stop
        (12.473, 4.24, (1.55332, 71.7)),
        (-73.982, 3.88, None),
        (22.017, 0.5, (1.834, 37.2)),
        (11.988, 0.9, None),
        (16.501, 0.5, (2.00069, 25.5)),  # 15
        (11.19, 4.83, (1.4971, 81.6)),
        (-29.406, 0.15, None),
        (10.793, 2.77, (1.53775, 74.7)),
        (51.831, d19, None),
        (-320.813, 0.5, (1.58313, 59.4)),  # 20
        (7.958, d21, None),
        (85.369, 1.78, (1.59522, 67.7)),
        (-17.226, 3.54, None),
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
