"""US8194317B2/example-3: zoom lens, 14 elements, 41.302 to 192.991 mm, f/3.6 to 5.8. RayOptics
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
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d10, d15, d25, d29
    1: (41.3024, 3.59997, 15.3082, 1.8818, 6.7906, 13.0171, 19.0991, 21.7754),
    2: (89.3487, 4.12017, None, 28.9308, 2.0677, 8.8851, 12.5989, 29.6883),
    3: (192.9906, 5.8006, None, 39.1703, 3.5347, 1.1406, 1.41, 55.7664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, -1.38925e-05, -7.9468e-08, 1.02088e-09, -1.01779e-11),
}  # fmt: skip


def rows(d6, d10, d15, d25, d29):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.386, 1.2, (1.84666, 23.8)),  # 1
        (56.2006, 0.0, None),
        (56.2006, 4.9035, (1.497, 81.6)),
        (-380.0103, 0.2031, None),
        (43.1236, 4.1114, (1.48749, 70.4)),  # 5
        (168.4493, d6, None),
        (245.6357, 0.8009, (1.90366, 31.3)),
        (18.7367, 2.182, None),
        (27.7507, 2.2733, (1.84666, 23.8)),
        (-192.775, d10, None),  # 10
        (-43.669, 0.8029, (1.83481, 42.7)),
        (22.5431, 0.1, None),
        (21.1194, 1.4779, (1.92286, 20.9)),
        (44.9677, 9.6364, None),
        (0.0, d15, None),  # 15: stop
        (-2674.4619, 1.9955, (1.497, 81.6)),
        (-44.585, 4.028, None),
        (313.8318, 1.7559, (1.58913, 61.3)),
        (-78.0812, 0.6269, None),
        (151.5904, 2.1421, (1.92286, 20.9)),  # 20
        (39.3754, 1.4116, None),
        (68.8371, 2.7169, (1.497, 81.6)),
        (-45.9082, 0.2, None),
        (31.5475, 2.7131, (1.58913, 61.3)),
        (-218.7851, d25, None),  # 25
        (-2859.549, 0.8962, (1.68966, 53)),
        (16.5632, 0.5876, None),
        (21.7099, 1.3, (1.84666, 23.8)),
        (34.3624, d29, None),
        (0.0, 4.2, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
        (0.0, 0.00136, None),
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
