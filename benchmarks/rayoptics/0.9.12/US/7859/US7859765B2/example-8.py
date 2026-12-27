"""US7859765B2/example-8: zoom lens, 9 elements, 6.46 to 18.7 mm, f/3.49 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d19
    1: (6.46, 3.49, 33.925, 0.4, 13.39, 9.24, 0.99),
    2: (10.9, 4.49, None, 3.58, 5.05, 9.66, 5.73),
    3: (18.7, 6.0, None, 0.5, 0.61, 11.01, 11.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.13, 1.49423e-04, 3.98047e-06, 2.85983e-07, -1.22151e-08),
    5: (0.0, 4.31902e-04, 1.03352e-06, 6.40435e-07, 0.0),
    6: (0.0, 3.01985e-04, -5.22165e-06, 8.38311e-07, 0.0),
    11: (0.0, -9.15326e-05, 1.09818e-05, -8.91733e-07, 3.13179e-08),
    13: (0.0, 2.19372e-04, 2.60634e-06, 8.86538e-07, 0.0),
    14: (0.0, 9.02367e-04, 5.48721e-07, 3.95804e-06, -2.56278e-09),
    18: (0.0, 1.39268e-04, -8.05906e-06, 2.76445e-06, -1.57684e-07),
}  # fmt: skip


def rows(d6, d11, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.7, (1.90366, 31.32)),  # 1
        (9.319, 1.3, None),
        (0.0, 6.1, (1.883, 40.8)),
        (0.0, 0.2, None),
        (76.833, 1.37, (1.80139, 45.45)),  # 5
        (-19.455, d6, None),
        (-13.947, 0.7, (1.898, 34.01)),
        (-23.872, 0.3, None),
        (-61.238, 0.7, (1.883, 40.76)),
        (7.884, 1.54, (1.82114, 24.06)),  # 10
        (1064.449, d11, None),
        (0.0, -0.5, None),  # 12: stop
        (6.337, 2.34, (1.883, 40.8)),
        (8.032, 1.0, None),
        (16.358, 2.66, (1.60738, 56.81)),  # 15
        (-5.076, 0.6, (1.92286, 20.88)),
        (-10.232, d17, None),
        (-4.811, 3.0, (1.497, 81.54)),
        (-7.0, d19, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.36, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
