"""US10185131B2/example-14: zoom lens, 9 elements, 9.6 to 18.43 mm, f/3.63 to 5.78. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (9.6, 3.63, 53.39, 22.18, 3.88, 5.0),
    2: (13.58, 4.6, None, 12.33, 3.77, 8.17),
    3: (18.43, 5.78, None, 6.53, 3.34, 12.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.85747e-06, -1.02676e-07, 5.72335e-10, 0.0),
    4: (0.0, -2.74806e-05, -2.27684e-07, 0.0, 0.0),
    8: (0.0, -7.8237e-05, -3.93359e-07, 0.0, 0.0),
    9: (0.0, 5.84011e-05, 5.78357e-07, 0.0, 0.0),
    13: (0.0, -8.31381e-05, -1.97851e-06, 1.5483e-08, -2.3742e-09),
    17: (0.0, 1.62502e-04, -6.60527e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.362, 0.51, (1.94595, 17.98)),  # 1
        (11.523, 6.93, None),
        (-311.41, 0.5, (1.8061, 40.92)),
        (14.616, 2.63, None),
        (20.325, 4.0, (1.94595, 17.98)),  # 5
        (229.857, d6, None),
        (0.0, 1.2, None),  # 7: stop
        (8.1, 2.33, (1.497, 81.61)),
        (-783.952, 3.82, None),
        (26.179, 1.95, (1.497, 81.61)),  # 10
        (-20.083, 0.5, (2.00069, 25.46)),
        (206.331, 1.0, None),
        (43.679, 4.31, (1.58313, 59.38)),
        (-5.929, 0.5, (1.8061, 40.92)),
        (-17.567, d15, None),  # 15
        (-8.2, 0.5, (1.497, 81.61)),
        (-32.744, d17, None),
        (0.0, 2.6, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
