"""US12360349B2/example-2: zoom lens, 14 elements, 9.28 to 17.46 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d16, d22, d24
    1: (9.28, 4.12, 63.97, 20.04, 3.45, 3.11, 13.0),
    2: (13.27, 4.12, 56.44, 8.07, 2.91, 3.72, 17.96),
    3: (17.46, 4.12, 51.1, 1.47, 2.24, 4.37, 23.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.68563e-06, 1.13383e-08, -5.34353e-11, 9.9213e-14, -9.28575e-17, 3.46574e-20),
    2: (-2.88595, 4.69727e-05, -2.52131e-08, 5.96275e-11, -4.24223e-13, 4.44692e-16, 2.58187e-20),
    23: (0.0, -5.67278e-05, 1.43835e-07, -3.07928e-09, 9.76724e-12, 1.90744e-14, 0.0),
}  # fmt: skip


def rows(d10, d16, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.256, 2.2, (1.72916, 54.7)),  # 1
        (17.118, 2.79, None),
        (24.198, 1.4, (2.001, 29.1)),
        (15.482, 9.78, None),
        (93.291, 1.3, (1.72916, 54.7)),  # 5
        (17.451, 5.47, None),
        (-89.287, 1.3, (1.497, 81.5)),
        (25.838, 0.2, None),
        (22.822, 5.58, (1.738, 32.3)),
        (-84.298, d10, None),  # 10
        (0.0, 1.24, None),  # 11: stop
        (16.172, 1.0, (1.98612, 16.5)),
        (11.597, 5.85, (1.51742, 52.4)),
        (-16.472, 1.0, (1.90043, 37.4)),
        (16.494, 3.89, (1.8081, 22.8)),  # 15
        (-32.381, d16, None),
        (15.972, 1.2, (2.0509, 26.9)),
        (12.131, 8.38, (1.497, 81.5)),
        (-36.138, 0.15, None),
        (20.739, 1.2, (1.95375, 32.3)),  # 20
        (10.634, 11.55, (1.43875, 94.7)),
        (51.02, d22, None),
        (-42.509, 1.5, (2.00069, 25.5)),
        (-81.533, d24, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
