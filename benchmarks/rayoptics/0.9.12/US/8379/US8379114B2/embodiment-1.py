"""US8379114B2/embodiment-1: zoom lens, 13 elements, 4.647 to 43.654 mm, f/3.22 to 6.13. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23, d25
    1: (4.6466, 3.21632, 42.0235, 0.3, 16.0289, 1.5129, 2.4853, 4.7679, 0.779364),
    2: (14.2428, 4.83255, None, 7.6536, 5.67, 7.4323, 3.9951, 4.5287, 0.751535),
    3: (43.6536, 6.12759, None, 17.95, 0.5031, 11.3336, 5.9037, 2.6676, 0.738896),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -8.94401e-04, 6.21567e-05, -1.98151e-06, 2.99161e-08, -1.77821e-10, 0.0),
    8: (0.0, -1.0603e-03, 2.36965e-05, 1.64213e-06, -5.56501e-08, -1.14121e-09, 0.0),
    9: (0.0, 5.29698e-05, -3.6882e-06, 3.32156e-07, -6.16745e-09, 0.0, 0.0),
    14: (0.0, -7.42045e-04, -9.81495e-06, -1.14627e-05, 2.41648e-06, -2.74102e-07, 1.22994e-08),
    15: (0.0, 6.07823e-04, -6.47865e-05, 4.56339e-06, -2.28093e-07, -1.28148e-08, 3.13084e-09),
    19: (0.0, 1.9016e-04, 8.06372e-05, 5.0236e-06, -1.29991e-06, 0.0, 0.0),
    20: (0.0, -3.85673e-04, 1.93928e-05, -8.2395e-07, 4.98393e-09, 0.0, 0.0),
    22: (0.0, 1.33733e-03, -8.4085e-05, 5.2102e-06, -1.89946e-07, 2.92945e-09, 0.0),
    23: (0.0, 1.25012e-03, -9.34022e-05, 5.55813e-06, -2.00544e-07, 3.06426e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.3493, 0.65, (1.84666, 23.8)),  # 1
        (21.4775, 0.01, (1.56732, 42.8)),
        (21.4775, 2.038, (1.497, 81.6)),
        (147.0718, 0.15, None),
        (26.4904, 1.6186, (1.7725, 49.6)),  # 5
        (130.7019, d6, None),
        (57.01, 0.3, (1.84973, 40.6)),
        (5.4504, 3.0783, None),
        (-17.3738, 0.4, (1.772, 50)),
        (41.7644, 0.1501, None),  # 10
        (15.4889, 1.198, (1.94595, 18)),
        (-395.3034, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (5.0726, 1.8732, (1.51776, 69.9)),
        (-14.5216, 0.2909, None),  # 15
        (7.309, 1.1464, (1.6968, 55.5)),
        (-66.8249, 0.01, (1.56732, 42.8)),
        (-66.8249, 0.3, (1.684, 31.3)),
        (3.8759, d19, None),
        (12.6381, 0.5, (1.684, 31.3)),  # 20
        (8.9393, d21, None),
        (26.9666, 1.6864, (1.58332, 59.1)),
        (-17.1298, d23, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
