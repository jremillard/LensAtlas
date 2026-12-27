"""US11668914B2/example-2: zoom lens, 27 elements, 72.45 to 192.999 mm, f/2.87 to 2.93. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d35, d39, d41, d47
    1: (72.45, 2.87323, 16.9028, 1.0, 43.6861, 1.0, 2.4, 19.5014, 9.3087, 1.116958),
    2: (120.09, 2.92041, None, 22.1603, 20.3406, 3.1851, 5.2067, 19.6036, 6.3998, 1.129229),
    3: (192.9994, 2.92669, None, 40.7544, 0.9998, 3.9316, 2.4, 25.9734, 2.8368, 1.197941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    30: (9.70174, -4.09298e-06, -7.92148e-09, 9.96901e-11, -3.04923e-13, 3.79913e-16, 1.15209e-18),
    31: (-1.8344, 2.46038e-06, -3.85122e-09, 6.35691e-11, -2.6759e-14, -6.15399e-16, 2.63822e-18),
}  # fmt: skip


def rows(d6, d16, d18, d35, d39, d41, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.0139, 2.4, (1.90366, 31.3)),  # 1
        (74.8722, 1.4, None),
        (74.6372, 10.9501, (1.437, 95.1)),
        (-829.6154, 0.1999, None),
        (74.0274, 8.893, (1.437, 95.1)),  # 5
        (1409.0957, d6, None),
        (365.0673, 3.8244, (1.7552, 27.5)),
        (-208.5495, 0.2, None),
        (-1032.7864, 1.5, (1.70154, 41.1)),
        (38.8537, 8.9818, None),  # 10
        (-106.8872, 1.5, (1.497, 81.6)),
        (43.1263, 0.01, (1.56732, 42.8)),
        (43.1263, 5.9646, (1.90366, 31.3)),
        (-954.0521, 3.8139, None),
        (-50.8753, 1.5, (1.62299, 58.1)),  # 15
        (337.1163, d16, None),
        (69.9405, 6.0063, (1.834, 37.3)),
        (-130.2494, d18, None),
        (54.6833, 3.5, (1.497, 81.6)),
        (158.9681, 2.7, None),  # 20
        (0.0, 3.0, None),  # 21: stop
        (-180.4052, 4.0272, (1.437, 95.1)),
        (-41.0704, 0.01, (1.56732, 42.8)),
        (-41.0704, 1.2, (1.84666, 23.8)),
        (49.5553, 2.4, None),  # 25
        (36.9962, 1.5, (1.84666, 23.8)),
        (28.4576, 0.01, (1.56732, 42.8)),
        (28.4576, 6.0, (1.497, 81.6)),
        (453.2639, 0.3, None),
        (85.0188, 5.4, (1.58699, 59.5)),  # 30
        (-61.966, 3.0, None),
        (-49.361, 1.4, (1.58144, 40.9)),
        (-241.8839, 0.01, (1.56732, 42.8)),
        (-241.8839, 3.7, (1.84666, 23.8)),
        (-44.2061, d35, None),  # 35
        (2185.6377, 3.3, (1.86966, 20)),
        (-47.7177, 0.01, (1.56732, 42.8)),
        (-47.7177, 0.7, (1.70154, 41.1)),
        (34.8643, d39, None),
        (1195.4541, 3.6124, (1.72825, 28.3)),  # 40
        (-63.5801, d41, None),
        (-44.5694, 1.4, (1.84666, 23.8)),
        (816.0056, 0.2, None),
        (47.243, 4.39, (1.65844, 50.9)),
        (161.7396, 31.0, None),  # 45
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d47, None),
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
