"""US10095011B2/table-1: zoom lens, 18 elements, 16.52 to 48.35 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.52, 2.9, 41.8, 2.626, 17.997, 7.37, 37.297359),
    2: (28.36, 2.9, 26.7, 15.765, 7.398, 3.129, 49.961231),
    3: (48.35, 2.9, 16.3, 29.757, 1.1, 0.854, 64.367439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.893e-05, -2.609e-08, 7.632e-11, -1.299e-13, 3.14e-16),
    27: (0.0, 2.537e-05, -2.027e-09, 5.038e-11, -5.617e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (248.342, 1.5, (1.84666, 23.8)),  # 1
        (95.44, 4.542, (1.7725, 49.6)),
        (499.141, 0.15, None),
        (54.444, 4.584, (1.7725, 49.6)),
        (123.687, d5, None),  # 5
        (96.321, 0.2, (1.52972, 42.7)),
        (55.321, 1.2, (1.883, 40.8)),
        (15.77, 9.661, None),
        (-45.755, 1.0, (1.883, 40.8)),
        (61.022, 0.658, None),  # 10
        (47.797, 4.447, (1.65412, 39.7)),
        (-34.77, 1.914, None),
        (-18.669, 0.9, (1.72916, 54.7)),
        (62.955, 3.285, (1.84666, 23.8)),
        (-50.625, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (48.041, 4.569, (1.804, 46.6)),
        (-61.324, 0.2, None),
        (41.565, 3.351, (1.497, 81.6)),
        (358.984, 2.34, None),  # 20
        (-41.141, 1.2, (1.883, 40.8)),
        (114.231, d22, None),
        (36.124, 5.12, (1.497, 81.6)),
        (-44.979, 2.737, None),
        (9318.559, 2.179, (1.84666, 23.8)),  # 25
        (85.561, 0.5, (1.52972, 42.7)),
        (-694.915, 1.882, None),
        (-61.581, 0.9, (1.90366, 31.3)),
        (40.782, 5.9, (1.497, 81.6)),
        (-41.987, 1.0, None),  # 30
        (1027.636, 4.906, (1.744, 44.8)),
        (-36.676, d32, None),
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
