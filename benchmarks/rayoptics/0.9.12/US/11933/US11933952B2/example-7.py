"""US11933952B2/example-7: zoom lens, 22 elements, 20.64 to 49.74 mm, f/2.76 to 2.75. RayOptics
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
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d17, d24, d30
    1: (20.64, 2.76, 49.9, 18.03, 29.31, 1.79, 14.61),
    2: (24.61, 2.76, None, 11.3, 27.27, 12.38, 12.79),
    3: (29.34, 2.76, None, 7.26, 22.99, 23.12, 10.37),
    4: (49.74, 2.75, None, 4.94, 0.92, 56.64, 1.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.0367673e-06, -5.7221931e-10, 1.4059939e-13, -2.8220983e-18),
    3: (0.0, -9.3859803e-07, 2.045605e-11, 5.5100851e-13, -3.3705231e-16),
    16: (0.0, 4.5602447e-07, 9.6586566e-11, 8.0367276e-14, 1.8960652e-17),
    40: (0.0, 3.7333972e-06, 2.4280142e-10, 1.3615435e-12, -1.545624e-15),
}  # fmt: skip


def rows(d15, d17, d24, d30):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (183.63, 1.99, (1.72916, 54.68)),  # 1
        (36.3726, 19.63, None),
        (588.2514, 1.99, (1.738, 32.33)),
        (95.8733, 11.0, None),
        (-95.9807, 2.01, (1.6956, 59.05)),  # 5
        (-312.7882, 4.35, (1.80518, 25.46)),
        (-99.2144, 1.33, None),
        (-84.9176, 1.99, (1.48563, 85.19)),
        (1848.0785, 0.98, None),
        (363.4146, 7.06, (1.61266, 44.46)),  # 10
        (-98.3427, 0.12, None),
        (129.0934, 1.5, (1.84666, 23.78)),
        (88.1669, 6.64, None),
        (92.8472, 1.49, (1.72825, 28.46)),
        (59.4033, d15, None),  # 15
        (153.1363, 3.53, (1.883, 40.76)),
        (10434.0066, d17, None),
        (364.103, 4.21, (1.55232, 63.46)),
        (-99.6518, 1.29, (1.85, 27.03)),
        (-287.9146, 0.11, None),  # 20
        (84.2404, 3.96, (1.497, 81.61)),
        (1039.952, 11.84, None),
        (88.0212, 5.75, (1.497, 81.61)),
        (-191.1331, d24, None),
        (0.0, 1.88, None),  # 25: stop
        (74.1354, 4.75, (1.84666, 23.78)),
        (-52.1546, 1.0, (1.8485, 43.79)),
        (67.7183, 5.15, None),
        (-37.3171, 1.06, (1.90043, 37.37)),
        (-410.6976, d30, None),  # 30
        (204.4578, 1.06, (1.8485, 43.79)),
        (42.9129, 9.48, (1.59282, 68.62)),
        (-47.0053, 0.53, None),
        (56.74, 9.81, (1.497, 81.61)),
        (-54.1931, 0.57, None),  # 35
        (51.6339, 3.52, (1.55298, 55.07)),
        (124.82, 3.83, None),
        (-110.4462, 1.57, (1.8, 29.84)),
        (42.3955, 5.89, (1.437, 95.1)),
        (-617.5886, 46.12, None),  # 40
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
