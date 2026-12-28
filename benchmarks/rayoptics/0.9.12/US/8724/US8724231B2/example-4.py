"""US8724231B2/example-4: zoom lens, 11 elements, 5.73 to 89.77 mm, f/3.5 to 5.49. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d24
    1: (5.73, 3.5, 31.43, 0.5, 6.75, 17.21, 5.79, 5.29, 4.897793),
    2: (22.0, 4.59, 9.04, 10.5, 5.1, 6.55, 6.6, 15.21, 4.902251),
    3: (89.77, 5.49, 2.23, 17.5, 4.8, 4.3, 23.79, 0.1, 4.945353),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.27484e-04, 1.69367e-05, -3.96934e-07, 3.67104e-09),
    7: (-1.79858, 1.66303e-04, 2.60989e-05, 3.77154e-08, 1.84548e-08),
    13: (-0.556364, -5.59307e-05, 6.34812e-07, -1.11004e-08, 0.0),
    14: (0.0, 1.38992e-04, 0.0, 0.0, 0.0),
    20: (-4.82233, 3.65336e-05, 7.10381e-06, -3.92807e-07, 1.65954e-08),
    21: (0.0, 6.02068e-05, -1.64175e-06, 3.06501e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.269, 1.1, (1.84666, 23.8)),  # 1
        (26.489, 5.05, (1.497, 81.5)),
        (-76.755, 0.1, None),
        (21.031, 3.33, (1.7725, 49.6)),
        (75.809, d5, None),  # 5
        (-46.672, 1.05, (1.85135, 40.1)),
        (13.268, 2.42, None),
        (-8.325, 0.6, (1.883, 40.8)),
        (8.584, 0.1, None),
        (9.151, 1.9, (1.94595, 18)),  # 10
        (-84.808, d11, None),
        (0.0, d12, None),
        (6.467, 4.0, (1.51633, 64.1)),
        (-21.838, 1.0, None),
        (0.0, 1.0, None),  # 15: stop
        (89.305, 0.6, (1.85026, 32.3)),
        (6.084, 1.09, None),
        (7.546, 3.64, (1.51742, 52.4)),
        (-7.668, 0.6, (1.883, 40.8)),
        (-22.132, d20, None),  # 20
        (19.312, 2.83, (1.48749, 70.2)),
        (-43.947, d22, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, d24, None),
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
