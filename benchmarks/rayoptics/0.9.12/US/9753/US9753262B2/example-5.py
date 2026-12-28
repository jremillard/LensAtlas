"""US9753262B2/example-5: zoom lens, 9 elements, 12.88 to 48.6 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17, d19
    1: (12.88, 2.8, 35.45, 29.77, 3.42, 2.71, 0.8),
    2: (23.1, 3.5, 24.37, 12.51, 5.61, 6.53, 4.01),
    3: (48.6, 5.0, 13.03, 0.41, 12.54, 17.71, 5.17),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.13733e-05, -6.65008e-08, 1.25579e-10),
    2: (0.0, -2.26305e-05, 2.41249e-08, -6.972e-10),
    3: (0.0, 4.36681e-06, 8.2551e-08, -7.00216e-11),
    6: (-1.07279, 5.86527e-06, -5.25221e-08, 0.0),
    7: (0.0, 8.68413e-06, -5.85609e-08, 0.0),
    13: (0.0, 0.0, 6.81143e-08, 3.19707e-10),
    16: (0.0, 3.33715e-05, 1.29365e-06, -1.3816e-08),
    17: (0.0, 3.33381e-05, 7.31822e-07, -1.02029e-08),
}  # fmt: skip


def rows(d4, d13, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-50.467, 1.0, (1.85135, 40.1)),  # 1
        (16.021, 3.0, None),
        (51.134, 2.14, (2.00178, 19.3)),
        (-350.0, d4, None),
        (0.0, -0.1, None),  # 5
        (20.562, 2.95, (1.76238, 35.9)),
        (-92.582, 0.5, None),
        (17.542, 3.52, (1.59141, 61)),
        (-224.839, 0.5, (1.87229, 22.1)),
        (16.071, 1.77, None),  # 10
        (0.0, 8.5, None),  # 11: stop
        (27.679, 3.36, (1.5938, 60.9)),
        (-39.756, d13, None),
        (38.187, 2.0, (1.54553, 64.4)),
        (0.0, 2.16, None),  # 15
        (-13.723, 0.7, (1.85135, 40.1)),
        (293.381, d17, None),
        (68.682, 4.0, (1.83902, 38.4)),
        (-51.872, d19, None),
        (0.0, 1.55, (1.51633, 64.1)),  # 20
        (0.0, 3.31, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
