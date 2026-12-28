"""US7760441B2/example-4: zoom lens, 8 elements, 6.45 to 30.99 mm, f/3.8 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (6.45, 3.8, 32.23, 0.4, 10.43, 3.95, 3.64),
    2: (9.28, 4.7, 23.3, 1.08, 7.92, 8.03, 2.92),
    3: (13.86, 5.0, 15.38, 4.83, 5.37, 8.71, 3.89),
    4: (20.72, 5.44, 10.34, 8.26, 3.84, 10.8, 3.16),
    5: (30.99, 5.82, 7.04, 10.73, 1.4, 12.26, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-7.057, 1.05631e-05, 2.58296e-07, -7.15692e-09, 6.55564e-11),
    4: (-50.483, 5.03604e-04, -1.55886e-05, 3.54867e-07, -3.55011e-09),
    5: (0.508, 8.33489e-04, 1.33975e-05, -2.05271e-06, 8.4431e-08),
    10: (-2.131, 1.32971e-03, -2.25779e-05, 7.72276e-07, 1.86111e-09),
    11: (6.891, 1.00237e-03, 5.07038e-06, 4.73737e-07, 5.99148e-10),
    14: (-80.919, 3.5513e-04, 8.43817e-07, -1.68853e-07, 3.23415e-09),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.732, 0.7, (1.84666, 23.78)),  # 1
        (13.986, 3.34, (1.58313, 59.38)),
        (-45.78, d3, None),
        (-20.27, 0.7, (1.52542, 55.78)),
        (8.571, 2.38, None),  # 5
        (-9.894, 0.53, (1.804, 46.57)),
        (29.964, 1.35, (1.92286, 18.9)),
        (-33.294, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (4.723, 2.5, (1.58313, 59.38)),  # 10
        (-13.496, 0.5, None),
        (6.692, 1.3, (1.92286, 18.9)),
        (3.35, d13, None),
        (33.603, 1.99, (1.8061, 40.92)),
        (-21.85, d15, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.59, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
