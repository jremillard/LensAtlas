"""US8203799B2/example-7: zoom lens, 8 elements, 5.98 to 17.3 mm, f/3.07 to 5.97. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.98015, 3.0714, 36.2, 7.95358, 0.50682, 6.0118),
    2: (10.17008, 4.0188, 20.4, 2.65507, 4.63038, 5.49708),
    3: (17.29991, 5.97, 12.3, 0.3972, 13.39461, 1.50202),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.2514e-05, 3.6095e-06, 0.0),
    2: (0.0, -4.3475e-04, 1.5498e-05, 0.0),
    4: (0.0, -1.1455e-03, 4.2262e-05, 0.0),
    5: (-2.6186, 1.5819e-02, -1.5794e-03, 9.3004e-05),
    7: (0.0, -1.4635e-02, -1.2864e-03, -1.585e-03),
    13: (0.0, -5.9435e-03, 3.3217e-04, -9.3556e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.9513, 0.8, (1.53071, 55.69)),  # 1
        (9.972, 0.7, (1.7629, 15.8)),
        (20.3506, 0.8, (1.53071, 55.69)),
        (9.2279, d4, None),
        (2.4445, 1.2, (1.7432, 49.34)),  # 5
        (3.4222, 0.15, (1.7629, 15.8)),
        (1.8664, 0.6, None),
        (0.0, 0.2, None),  # 8: stop
        (6.3242, 1.0, (2.0033, 28.27)),
        (-141.9999, d10, None),  # 10
        (-8.2165, 1.2, (1.7432, 49.34)),
        (-5.8953, d12, None),
        (-8.436, 0.6, (1.53071, 55.69)),
        (-6.6299, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.47867, None),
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
