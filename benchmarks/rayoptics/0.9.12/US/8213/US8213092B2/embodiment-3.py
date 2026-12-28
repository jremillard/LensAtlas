"""US8213092B2/embodiment-3: zoom lens, 8 elements, 4.6 to 34.8 mm, f/2.06 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.6, 2.06, 35.67, 23.62, 1.32, 4.45, 2.01),
    2: (17.75, 3.83, 12.32, 2.53, 10.7, 6.79, 5.93),
    3: (34.8, 7.0, 6.35, 1.11, 13.95, 22.58, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-102.46, -5.95762e-08, -1.59125e-06, 2.18339e-08, -6.54406e-11),
    2: (-1.37079, 3.17924e-04, -9.03382e-07, -1.05501e-07, 1.83889e-09),
    6: (-0.0329727, -8.51747e-05, -5.47206e-07, -1.00077e-08, -1.23893e-09),
    7: (-5281810.0, -4.86617e-05, -2.25856e-06, 5.22847e-08, -2.81583e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-49.193, 1.0, (1.84862, 40)),  # 1
        (6.764, 2.69, None),
        (13.411, 1.8, (1.92286, 18.9)),
        (32.05, d4, None),
        (0.0, -0.6, None),  # 5: stop
        (9.501, 2.2, (1.84862, 40)),
        (35732.396, 0.38, None),
        (8.427, 2.4, (1.7432, 49.3)),
        (-11.098, 0.9, (2.0033, 28.3)),
        (5.837, 1.3, None),  # 10
        (25.654, 1.4, (1.7725, 49.6)),
        (-16.14, 0.0, None),
        (0.0, d13, None),
        (0.0, 0.1, None),
        (-106.989, 0.65, (1.883, 40.8)),  # 15
        (35.455, d16, None),
        (15.245, 1.8, (1.7725, 49.6)),
        (-133.537, d18, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.64, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
