"""US9274326B2/embodiment-1: zoom lens, 9 elements, 2.85 to 13.159 mm, f/3.03 to 7.18. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d14, d16, d20
    1: (2.85, 3.03406, None, 9.9567, 3.0353, 1.386, 0.556023),
    2: (5.9056, 4.49182, 36.0, 4.4226, 2.646, 5.5587, 0.534796),
    3: (13.1588, 7.17697, 16.3, 0.5, 4.65, 10.0714, 0.465198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -7.86733e-04, 7.82599e-06, -1.84746e-06, 5.79516e-08, -1.03121e-09, 0.0),
    4: (0.0, -4.94021e-04, 5.31701e-05, -2.00273e-06, 3.38548e-08, -3.13398e-10, 0.0),
    5: (0.0, 1.27038e-04, 1.48811e-04, 6.14678e-06, -9.91045e-07, 2.57315e-08, -2.43944e-10),
    6: (0.0, -1.08448e-03, 1.82487e-04, -1.15643e-05, 2.21533e-08, 2.58121e-08, -6.0063e-10),
    7: (0.0, -1.23095e-03, 2.16235e-04, -3.597e-05, 3.2691e-06, -1.4741e-07, 3.13837e-09),
    9: (2.25834, -4.34026e-03, -9.18776e-04, 1.48894e-04, -4.11546e-05, 0.0, 0.0),
    10: (0.0, 1.76847e-03, -1.68468e-04, 5.83587e-05, -5.32039e-06, 0.0, 0.0),
    15: (0.0, -6.45503e-03, 8.85654e-04, -9.70663e-05, 6.6558e-06, 0.0, 0.0),
    16: (0.0, -5.73196e-03, 8.40853e-04, -9.10932e-05, 5.19715e-06, 0.0, 0.0),
    17: (0.0, 7.12216e-03, -7.52511e-04, 4.63397e-05, -9.81215e-07, 0.0, 0.0),
    18: (0.0, 1.44194e-02, -1.53053e-03, 8.93429e-05, -1.84212e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.9517, 0.3, (1.883, 40.8)),  # 1
        (5.9712, 0.1979, (1.51358, 51.6)),
        (5.387, 3.5604, None),
        (59.29, 0.3, (1.8047, 41)),
        (7.0137, 0.7508, None),  # 5
        (6.675, 1.4908, (2.102, 16.8)),
        (9.9107, d7, None),
        (0.0, -0.2, None),  # 8: stop
        (4.2653, 1.1231, (1.51845, 70)),
        (-17.0783, 1.1792, None),  # 10
        (6.027, 0.3, (2.00272, 19.3)),
        (3.9069, 0.5039, None),
        (11.8362, 1.4139, (1.497, 81.6)),
        (-5.9621, d14, None),
        (-29.0076, 0.3, (1.51845, 70)),  # 15
        (8.0208, d16, None),
        (-14.9638, 1.0017, (1.6355, 23.9)),
        (-5.9848, 0.31, None),
        (0.0, 0.6, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
