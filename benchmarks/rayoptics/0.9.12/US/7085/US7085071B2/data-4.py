"""US7085071B2/data-4: zoom lens, 8 elements, 5.002 to 14.6 mm, f/2.82 to 4.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d16
    1: (5.00151, 2.8223, 32.5, 1.49971, 8.70172, 5.99374, 3.35911, 1.30077),
    2: (8.70017, 3.4914, 18.8, 5.85028, 4.34758, 3.54173, 5.92333, 1.18795),
    3: (14.5999, 4.3598, 11.6, 9.30131, 0.90015, 1.00056, 8.63544, 1.01765),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.3188e-04, -2.7049e-06, 1.5176e-08),
    3: (0.0, -2.7285e-04, -3.8722e-07, -3.3127e-09),
    5: (0.0, 1.9559e-04, 1.1706e-05, -6.1169e-07),
    6: (0.0, -8.5939e-04, 1.7473e-05, -2.9463e-06),
    10: (0.0, -1.0831e-04, 2.2118e-07, -2.0957e-06),
    11: (0.0, 1.3033e-04, 4.7877e-06, -2.8645e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-12.015, 11.5002, (1.68893, 31.07)),  # 1
        (0.0, 0.15, None),
        (9.6706, 2.8, (1.6935, 53.21)),
        (-1256.8092, d4, None),
        (-13.5835, 0.9, (1.8061, 40.92)),  # 5
        (5.029, 0.7, None),
        (7.9277, 1.8, (1.7847, 26.29)),
        (-49.5064, d8, None),
        (0.0, d9, None),  # 9: stop
        (7.7617, 2.5, (1.7432, 49.34)),  # 10
        (-36.1068, 0.15, None),
        (5.361, 1.9996, (1.58913, 61.14)),
        (100.0, 0.7, (1.84666, 23.78)),
        (3.4724, d14, None),
        (7.4451, 2.0, (1.618, 63.33)),  # 15
        (114.2284, d16, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 20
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
