"""US8120850B2/example-5: zoom lens, 17 elements, 14.571 to 135.194 mm, f/4.16 to 5.83. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d31, d33
    1: (14.5708, 4.16329, 38.9333, 0.7, 2.9897, 20.1533, 9.4309, 2.777474),
    2: (44.3848, 4.96539, None, 21.5452, 3.4834, 9.3395, 26.945, 2.840443),
    3: (135.1938, 5.82732, None, 40.003, 7.0416, 2.4926, 40.6978, 2.812658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.29469e-05, -2.04795e-08, -2.6987e-10, 1.82078e-12, -4.05694e-15),
    12: (0.0, -5.27193e-05, 1.8447e-06, -2.6959e-08, 2.0979e-10, -3.43788e-13),
    13: (0.0, -4.85338e-05, 1.64899e-06, -2.62063e-08, 2.03012e-10, 0.0),
    15: (0.0, -1.3037e-06, 1.15937e-07, 1.237e-09, 1.54415e-10, 0.0),
    16: (0.0, 7.66841e-05, 1.1121e-07, 2.03485e-09, 1.99005e-10, 0.0),
    28: (0.0, -1.11851e-07, 1.14428e-06, -5.01498e-08, 1.1652e-09, -1.00877e-11),
}  # fmt: skip


def rows(d5, d11, d13, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.0543, 1.5, (1.84666, 23.8)),  # 1
        (47.8609, 7.82, (1.497, 81.6)),
        (-2811.6983, 0.15, None),
        (45.2212, 5.58, (1.58913, 61.3)),
        (159.805, d5, None),  # 5
        (76.2271, 1.5, (1.8061, 40.7)),
        (11.4872, 6.4985, None),
        (-25.3444, 0.8, (1.8042, 46.5)),
        (-144.4485, 0.2727, None),
        (26.8753, 3.55, (1.94595, 18)),  # 10
        (-79.3789, d11, None),
        (-22.5226, 1.1, (1.8061, 40.7)),
        (111.6551, d13, None),
        (0.0, 0.9003, None),  # 14: stop
        (15.7244, 3.34, (1.6935, 53.2)),  # 15
        (-97.7948, 0.5357, None),
        (15.9167, 2.6, (1.69962, 55.3)),
        (121.5586, 0.7, (2.00069, 25.5)),
        (13.5896, 1.1301, None),
        (39.5883, 3.88, (1.497, 81.6)),  # 20
        (-16.9733, 1.5686, None),
        (271.6774, 3.45, (1.84666, 23.8)),
        (-14.9572, 0.7, (1.83481, 42.7)),
        (17.3419, 2.5259, None),
        (52.6519, 2.63, (1.497, 81.6)),  # 25
        (-63.4734, 1.5942, None),
        (-14.3477, 1.1, (1.8061, 40.7)),
        (-25.3354, 0.15, None),
        (21.815, 5.47, (1.497, 81.6)),
        (-19.4075, 0.7, (1.7725, 49.6)),  # 30
        (-49.4021, d31, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d33, None),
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
