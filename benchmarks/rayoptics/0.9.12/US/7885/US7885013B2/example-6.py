"""US7885013B2/example-6: zoom lens, 10 elements, 5.12 to 49.12 mm, f/3.31 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.31, 40.01, 0.2, 16.21, 3.53, 3.69),
    2: (8.82, 4.22, 23.51, 3.69, 12.0, 8.15, 3.3),
    3: (15.93, 5.07, 13.39, 8.52, 8.32, 12.37, 3.49),
    4: (28.29, 5.81, 7.72, 13.2, 5.37, 15.72, 3.34),
    5: (49.12, 6.0, 4.485, 17.05, 1.25, 16.45, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.47947e-06, -1.14895e-10, -7.3427e-11, 2.62802e-13),
    6: (0.487, 6.04053e-05, 7.39262e-06, -3.44043e-07, 2.04347e-09),
    9: (-2.956, -3.3864e-04, -8.97078e-07, 6.18615e-08, -5.19623e-09),
    11: (0.983, -1.18677e-03, -3.05018e-05, -3.05952e-06, 5.76584e-08),
    12: (-9.993, 4.92954e-04, 2.24028e-05, -3.36465e-06, 5.75191e-07),
    16: (0.0, 6.91126e-05, -1.44097e-06, 0.0, 0.0),
    17: (0.0, 9.8041e-05, -3.86622e-06, 4.27893e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.198, 0.8, (2.0017, 20.64)),  # 1
        (17.942, 3.62, (1.7725, 49.6)),
        (-154.362, d3, None),
        (-144.967, 0.6, (1.816, 46.62)),
        (5.98, 0.3, (1.63494, 23.22)),  # 5
        (7.011, 2.75, None),
        (-89.617, 1.36, (2.10225, 16.79)),
        (-20.683, 0.7, (1.83481, 42.71)),
        (148.535, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.462, 2.38, (1.6935, 53.21)),
        (-20.953, 0.1, None),
        (5.602, 1.46, (1.497, 81.54)),
        (39.362, 0.7, (2.0033, 28.27)),
        (3.555, d15, None),  # 15
        (22.339, 2.63, (1.76802, 49.24)),
        (-18.692, d17, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.37, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
