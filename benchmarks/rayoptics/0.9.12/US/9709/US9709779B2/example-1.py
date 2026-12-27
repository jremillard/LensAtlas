"""US9709779B2/example-1: zoom lens, 19 elements, 10.3 to 97 mm, f/4.08 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d33
    1: (10.3, 4.08, 40.21108, 2.1, 19.87565, 4.4906, 3.02442, 14.049311),
    2: (50.00021, 5.79, None, 29.30442, 4.17251, 3.80672, 3.70831, 32.952651),
    3: (97.00042, 5.83, None, 39.87067, 2.0, 1.6, 5.91502, 34.063803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-20.0, 9.19258e-05, -6.71049e-07, 3.76181e-09, -1.11659e-11),
    21: (-13.2727, 1.25451e-05, 1.56196e-07, -2.20815e-09, 0.0),
    33: (-0.9208, -8.91367e-05, -1.72158e-06, 2.40673e-08, -6.77013e-10),
}  # fmt: skip


def rows(d5, d13, d14, d17, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.9416, 1.6, (2.001, 29.14)),  # 1
        (37.462, 7.65, (1.49782, 82.57)),
        (-339.5674, 0.1, None),
        (41.6639, 5.55, (1.883, 40.66)),
        (520.6025, d5, None),  # 5
        (2429.7649, 1.0, (1.85135, 40.1)),
        (8.6673, 5.75, None),
        (-10.8429, 1.0, (1.48749, 70.31)),
        (-45.5363, 0.85, None),
        (52.5147, 3.1, (1.80809, 22.74)),  # 10
        (-17.4657, 0.3, None),
        (-16.1357, 1.0, (1.954, 33.46)),
        (-39.2793, d13, None),
        (0.0, d14, None),  # 14: stop
        (29.3843, 1.0, (1.90265, 35.73)),  # 15
        (14.8567, 2.8, (1.71999, 50.27)),
        (-55.559, d17, None),
        (13.5564, 3.35, (1.49782, 82.57)),
        (-24.9755, 1.0, (1.95, 29.37)),
        (-183.0794, 2.15, None),  # 20
        (-145.2052, 2.25, (1.80244, 25.55)),
        (-14.78, 1.0, (1.76684, 46.78)),
        (23.7425, 2.8, None),
        (25.8106, 3.0, (1.5168, 63.88)),
        (-15.0644, 0.1, None),  # 25
        (-568.8377, 3.0, (1.56883, 56)),
        (-9.3137, 1.0, (1.954, 33.46)),
        (98.3635, 0.1, None),
        (15.0059, 1.0, (1.95, 29.37)),
        (7.0809, 4.25, (1.64769, 33.73)),  # 30
        (-21.2496, 1.45, None),
        (-11.4669, 1.0, (1.7433, 49.32)),
        (-29.8012, d33, None),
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
