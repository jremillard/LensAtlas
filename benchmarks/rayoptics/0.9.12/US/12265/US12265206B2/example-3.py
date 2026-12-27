"""US12265206B2/example-3: zoom lens, 10 elements, 4.92 to 21.13 mm, f/2.07 to 4.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d19
    1: (4.92, 2.07, 44.4, 13.78, 0.77),
    2: (13.03, 3.29, None, 2.89, 7.5),
    3: (21.13, 4.5, None, 0.35, 14.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.44424e-04, 1.67835e-06, -3.23823e-08, 2.05884e-09),
    8: (0.0, -4.09901e-04, -1.49287e-05, -1.67695e-06, 8.48762e-09),
    9: (0.0, 7.93148e-05, 2.4494e-06, -2.77573e-06, 8.95995e-08),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.927, 0.6, (2.0509, 26.9)),  # 1
        (11.639, 1.33, (1.6935, 53.2)),
        (16.486, 3.02, None),
        (-10.843, 0.45, (1.497, 81.5)),
        (12.934, 1.44, (1.95906, 17.5)),  # 5
        (49.257, d6, None),
        (0.0, 0.3, None),  # 7: stop
        (9.347, 1.7, (1.58313, 59.4)),
        (23.866, 0.15, None),
        (8.315, 3.74, (1.497, 81.5)),  # 10
        (-8.261, 0.36, None),
        (-21.277, 0.45, (1.95906, 17.5)),
        (119.493, 2.01, None),
        (16.345, 2.62, (1.8, 29.8)),
        (-48.763, 0.91, None),  # 15
        (-5.188, 0.45, (1.90366, 31.3)),
        (-10.584, 0.4, None),
        (17.591, 1.32, (1.95906, 17.5)),
        (19.063, d19, None),
        (0.0, 0.5, (1.52, 61.4)),  # 20
        (0.0, 2.7, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
