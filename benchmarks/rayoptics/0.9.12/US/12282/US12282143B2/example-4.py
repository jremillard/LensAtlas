"""US12282143B2/example-4: zoom lens, 15 elements, 18.531 to 116.743 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (18.531, 4.12, 41.4, 1.106, 30.332, 1.0, 21.261),
    2: (116.743, 4.12, None, 30.722, 0.938, 12.325, 9.714),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 7.6365798e-05, 0.0, -2.1155939e-06, 0.0, 4.7360768e-08, 0.0, -7.9557165e-10, 0.0, 9.3945159e-12, 0.0, -7.4097865e-14, 0.0, 3.6781808e-16, 0.0, -1.0328099e-18, 0.0, 1.246211e-21),
    7: (0.0, 6.56563e-05, 0.0, -8.1894174e-07, 0.0, -8.1175395e-08, 0.0, 5.9365823e-09, 0.0, -2.0049188e-10, 0.0, 3.9035325e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.5252595e-05, -3.026471e-05, 1.6365019e-05, -4.0352906e-06, 2.4445876e-07, 9.0481264e-08, -1.6990614e-08, -2.4546687e-10, 3.0825472e-10, -2.3134591e-11, -7.8885159e-13, 1.6291941e-13, -5.4632834e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.7334642e-05, -1.4230338e-05, 1.0076699e-05, -3.9769011e-06, 8.7530132e-07, -8.8655275e-08, -2.963301e-09, 2.0443086e-09, -2.8803409e-10, 2.5839625e-11, -1.8603928e-12, 9.7347431e-14, -2.434305e-15, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 4.6030309e-06, 0.0, -3.1452115e-07, 0.0, 9.9715681e-09, 0.0, -9.1528319e-11, 0.0, -1.5993264e-12, 0.0, 4.808181e-14, 0.0, -4.7819344e-16, 0.0, 2.1676321e-18, 0.0, -3.7724338e-21),
    24: (0.0, 1.9082135e-05, 0.0, 2.4850649e-07, 0.0, -1.7749577e-08, 0.0, 6.4558404e-10, 0.0, -1.24339e-11, 0.0, 1.3726712e-13, 0.0, -8.6374141e-16, 0.0, 2.863861e-18, 0.0, -3.8590661e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.81886, 1.65, (1.92286, 20.89)),  # 1
        (48.66373, 8.16, (1.59283, 68.63)),
        (921.75358, 0.11, None),
        (45.17296, 4.913, (1.77535, 50.3)),
        (132.08469, d5, None),  # 5
        (789.67895, 1.2, (1.8061, 40.73)),
        (12.81187, 5.804, None),
        (-26.27896, 0.65, (1.77535, 50.3)),
        (52.45468, 0.12, None),
        (32.17113, 3.733, (1.84666, 23.79)),  # 10
        (-32.17113, 0.624, None),
        (-21.38492, 0.919, (1.88299, 40.78)),
        (-55.1403, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (20.45744, 4.412, (1.497, 81.54)),  # 15
        (-49.65336, 1.863, None),
        (31.26125, 0.8, (1.91082, 35.25)),
        (14.21582, 6.419, (1.53775, 74.7)),
        (-23.31144, d19, None),
        (-82.49242, 1.955, (1.902, 25.26)),  # 20
        (-19.87652, 0.61, (1.78799, 47.47)),
        (25.17085, d22, None),
        (-208.13089, 5.612, (1.58313, 59.46)),
        (-16.82414, 0.389, None),
        (-20.20914, 1.355, (2.00069, 25.43)),  # 25
        (-61.28858, 2.11, None),
        (37691.41588, 4.4, (1.53172, 48.85)),
        (-31.78829, 8.0, None),
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 17.244, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
