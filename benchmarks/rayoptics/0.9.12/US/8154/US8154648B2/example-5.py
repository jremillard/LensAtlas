"""US8154648B2/example-5: zoom lens, 8 elements, 5.02 to 23.86 mm, f/2.86 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (5.02, 2.86, 41.81, 17.29, 3.64, 2.88),
    2: (11.41, 4.53, None, 5.69, 10.39, 1.99),
    3: (23.86, 6.0, None, 0.2, 21.35, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.62111e-04, -6.07086e-06, 5.9697e-08, 0.0),
    2: (0.0, 1.2231e-04, -1.34058e-05, -1.94237e-07, 0.0),
    4: (0.0, -1.65315e-04, 3.772e-06, -3.58859e-08, 0.0),
    6: (0.0, -5.94521e-04, -1.58611e-05, 3.19594e-07, 0.0),
    7: (0.0, 2.30559e-04, -3.27821e-06, 2.12462e-06, 0.0),
    14: (0.0, 6.53464e-05, -1.31379e-04, 7.46808e-06, -3.35062e-09),
    15: (0.0, 1.36585e-03, -1.67655e-04, 7.06557e-06, 3.48165e-08),
    16: (0.0, 2.4134e-03, -2.91695e-04, 1.12706e-05, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-125.379, 0.85, (1.85135, 40.1)),  # 1
        (6.533, 1.53, None),
        (10.567, 1.76, (2.00178, 19.3)),
        (21.169, d4, None),
        (0.0, 0.0, None),  # 5
        (4.591, 1.6, (1.58313, 59.38)),
        (32.489, 0.1, None),
        (10.167, 1.01, (1.883, 40.76)),
        (14.013, 0.6, (1.84666, 23.78)),
        (3.99, 0.6, None),  # 10
        (8.61, 1.0, (1.65475, 38.56)),
        (-35.265, 0.3, None),
        (0.0, d13, None),  # 13: stop
        (-14.6, 1.81, (1.55332, 71.68)),
        (-6.184, d15, None),  # 15
        (-6.509, 0.85, (1.5254, 56.25)),
        (-16.639, 0.3, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
