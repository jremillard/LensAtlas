"""US8149514B2/table-42: zoom lens, 7 elements, 5.786 to 26.8 mm, f/3.03 to 6.53. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d17
    1: (5.7864, 3.02921, 35.3303, 14.1463, 2.636, 4.2965, 0.401608),
    2: (11.4767, 4.55167, None, 5.2646, 8.5161, 4.0154, 0.346581),
    3: (26.7998, 6.53395, None, 0.2, 23.1569, 2.6861, 0.399819),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.45141, 7.96134e-04, 4.37615e-06, -3.49951e-06, 2.82588e-07, -9.66903e-09, 1.1904e-10),
    3: (0.0, 1.49295e-04, 1.49208e-06, -2.19105e-06, 1.69875e-07, -5.56163e-09, 6.49477e-11),
    5: (0.0, -8.65393e-04, -1.02618e-05, -2.85667e-07, -1.61372e-07, 3.2973e-08, -1.69534e-09),
    12: (0.0, 6.56179e-04, -9.84731e-08, -1.07336e-06, 1.54031e-07, -4.49727e-09, 0.0),
    13: (0.0, 8.30977e-04, -9.79112e-06, 1.21591e-06, 1.19379e-08, -1.54444e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.8804, 1.06, (1.8528, 39)),  # 1
        (6.23376, 1.504, None),
        (8.46665, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (6.1523, 1.8816, (1.68863, 52.8)),  # 5
        (-32.24219, 0.1, None),
        (8.16407, 1.4133, (1.83481, 42.7)),
        (-7.68828, 0.01, (1.56732, 42.8)),
        (-7.68828, 0.4, (1.71736, 29.5)),
        (3.50287, 0.985, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-35.85802, 1.334, (1.68863, 52.8)),
        (-10.1698, d13, None),
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d17, None),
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
