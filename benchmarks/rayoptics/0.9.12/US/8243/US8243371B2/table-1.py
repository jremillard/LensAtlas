"""US8243371B2/table-1: zoom lens, 11 elements, 5 to 73.01 mm, f/3.3 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (5.0, 3.3, 41.7, 0.535, 14.878, 2.529, 4.775, 0.594326),
    2: (18.0, 5.1, 12.1, 13.381, 6.389, 9.724, 7.046, 0.59909),
    3: (73.01, 6.0, 3.0, 26.958, 1.4, 16.189, 2.3, 0.599334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -6.065e-04, -2.753e-05, -5.901e-08, 0.0),
    12: (0.0, -3.782e-04, -2.572e-05, 1.966e-07, 0.0),
    14: (-1.0, -8.997e-06, 5.688e-05, -6.206e-06, 0.0),
    15: (0.0, 2.937e-04, 7.356e-05, -9.332e-06, 0.0),
    19: (0.0, 7.061e-04, -4.537e-05, 1.318e-06, 0.0),
    20: (0.0, 1.846e-03, -2.539e-05, -1.967e-06, 3.466e-08),
    21: (0.0, 1.2e-03, 7.061e-06, -1.84e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.448, 1.0, (1.90366, 31.3)),  # 1
        (18.804, 0.17, None),
        (18.873, 3.131, (1.59282, 68.6)),
        (65.68, 0.1, None),
        (28.739, 2.406, (1.59282, 68.6)),  # 5
        (399.6, d6, None),
        (52.632, 0.7, (1.83481, 42.7)),
        (6.772, 2.343, None),
        (-22.79, 0.7, (1.7725, 49.6)),
        (10.291, 0.1, None),  # 10
        (7.494, 1.4, (2.00178, 19.3)),
        (17.158, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (4.893, 1.42, (1.55332, 71.7)),
        (-15.359, 0.1, None),  # 15
        (5.483, 1.2, (1.497, 81.6)),
        (8.348, 0.7, (1.90366, 31.3)),
        (3.358, d18, None),
        (30.823, 2.333, (1.54358, 55.7)),
        (-7.032, 0.1, None),  # 20
        (-7.115, 0.7, (1.60641, 27.2)),
        (-15.392, d22, None),
        (0.0, 0.35, (1.5168, 64.2)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
