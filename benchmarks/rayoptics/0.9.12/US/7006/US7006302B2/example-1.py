"""US7006302B2/example-1: zoom lens, 8 elements, 39.341 to 144.956 mm, f/6.06 to 13.36. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (39.341, 6.06, 28.101, 3.0, 11.33, 7.81),
    2: (102.006, 10.2, 11.633, 13.62, 4.11, 32.24),
    3: (144.956, 13.36, 8.297, 15.87, 2.22, 48.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.67741e-04, 8.94559e-07, -1.35793e-08, -6.37372e-10),
    11: (0.0, 2.58526e-04, -1.09349e-06, 7.95652e-08, -1.49718e-09),
    14: (0.0, 4.06502e-04, -7.36202e-06, 6.46768e-08, -9.84586e-11),
    15: (0.0, 2.4848e-04, -5.57358e-06, 2.92518e-08, 2.76088e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.88, 1.1, (1.84666, 23.78)),  # 1
        (13.182, 0.2, None),
        (13.435, 3.51, (1.497, 81.54)),
        (126.489, d4, None),
        (-17.625, 0.9, (1.7859, 44.2)),  # 5
        (11.758, 2.84, (1.62004, 36.26)),
        (-15.495, 0.9, None),
        (0.0, 3.55, None),  # 8: stop
        (0.0, 3.45, None),
        (-81.821, 1.71, (1.52542, 55.78)),  # 10
        (-48.483, 2.37, None),
        (27.481, 3.85, (1.48749, 70.23)),
        (-21.524, d13, None),
        (-11.581, 2.19, (1.52542, 55.78)),
        (-12.965, 0.65, None),  # 15
        (-12.066, 1.5, (1.755, 52.32)),
        (309.603, d17, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
