"""US9207438B2/example-1: zoom lens, 16 elements, 18.6 to 193.27 mm, f/3.48 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d30
    1: (18.6, 3.48, 36.27, 1.18, 4.8, 28.6, 11.77, 38.09),
    2: (60.4, 4.98, 12.74, 30.51, 5.63, 12.17, 4.09, 63.96),
    3: (193.27, 5.88, 4.04, 56.25, 11.04, 2.46, 1.47, 77.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.35897e-06, -4.91712e-09, 1.41283e-12, 5.95554e-17),
    13: (0.0, -1.20124e-06, 1.03446e-08, -5.05143e-11, -1.11959e-12),
    20: (0.0, 2.73999e-06, 6.72334e-09, 7.09581e-11, -1.27996e-12),
    27: (0.0, -2.00157e-05, -2.42943e-08, 1.01958e-10, -3.98635e-13),
}  # fmt: skip


def rows(d5, d11, d13, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.227, 2.0, (1.90366, 31.3)),  # 1
        (61.298, 8.47, (1.497, 81.5)),
        (-579.136, 0.1, None),
        (60.082, 6.39, (1.603, 65.4)),
        (411.197, d5, None),  # 5
        (2255.189, 1.55, (1.816, 46.6)),
        (17.837, 6.6, None),
        (-76.484, 1.2, (1.816, 46.6)),
        (58.5, 0.1, None),
        (31.253, 5.66, (1.84666, 23.9)),  # 10
        (-56.963, d11, None),
        (-25.067, 1.0, (1.72916, 54.7)),
        (269.26, d13, None),
        (0.0, 0.38, None),  # 14: stop
        (55.473, 2.57, (1.6516, 58.5)),  # 15
        (-44.336, 0.1, None),
        (33.951, 3.64, (1.48749, 70.2)),
        (-27.965, 0.8, (1.84666, 23.9)),
        (-128.204, 1.42, None),
        (-60.556, 1.0, (1.67003, 47.2)),  # 20
        (21.942, 1.89, (1.84666, 23.9)),
        (48.455, d22, None),
        (27.549, 3.1, (1.48749, 70.2)),
        (149.861, 0.15, None),
        (31.779, 5.33, (1.497, 81.5)),  # 25
        (-36.741, 0.15, None),
        (-715.087, 1.09, (1.854, 40.4)),
        (24.341, 2.1, None),
        (83.257, 3.36, (1.83481, 42.7)),
        (-192.687, d30, None),  # 30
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
