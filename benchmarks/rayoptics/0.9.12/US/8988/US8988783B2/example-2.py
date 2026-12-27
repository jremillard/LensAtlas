"""US8988783B2/example-2: zoom lens, 13 elements, 12.25 to 39.15 mm, f/2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23
    1: (12.25, 2.88, 44.76, 0.6563, 17.6712, 0.9257, 3.9564),
    2: (22.46, 2.88, None, 9.9959, 5.2811, 3.5932, 10.6765),
    3: (39.15, 2.88, None, 25.8169, 2.0748, 1.3369, 24.4563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.3257e-06, 2.9586e-08, -1.3884e-10, 2.31e-13),
    7: (-0.2106, -4.2574e-06, 3.9977e-08, 6.3174e-10, 0.0),
    15: (-0.2102, -1.7046e-05, -4.0879e-08, 6.357e-11, 0.0),
    16: (-0.8706, -1.9028e-07, -1.6238e-08, -3.0427e-10, 2.5628e-12),
    20: (-0.0238, -2.9632e-05, 6.7538e-08, -1.0465e-10, 0.0),
    21: (-7.4102, 4.585e-05, 1.1735e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (402.829, 2.0, (1.92286, 20.88)),  # 1
        (130.2921, 3.535, (1.72916, 54.68)),
        (2906.2339, 0.1, None),
        (54.997, 5.798, (1.7725, 49.6)),
        (211.4953, d5, None),  # 5
        (171.3646, 1.5, (1.8061, 40.88)),
        (12.4749, 7.866, None),
        (-23.182, 1.0, (1.59282, 68.63)),
        (46.1881, 0.1, None),
        (31.2674, 7.576, (2.00069, 25.46)),  # 10
        (-80.2075, 2.691, None),
        (-17.1747, 1.0, (1.48749, 70.23)),
        (-30.5038, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (17.1223, 6.927, (1.497, 81.61)),  # 15
        (-55.4253, 4.917, None),
        (18.4472, 4.791, (1.497, 81.54)),
        (-25.8502, 1.0, (1.738, 32.26)),
        (16.2702, 2.404, None),
        (15.1109, 3.626, (1.58313, 59.38)),  # 20
        (-52.0293, d21, None),
        (161.0226, 1.0, (1.48749, 70.23)),
        (17.1999, d23, None),
        (0.0, 3.083, (1.6398, 34.46)),
        (-32.334, 11.2026, None),  # 25
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
