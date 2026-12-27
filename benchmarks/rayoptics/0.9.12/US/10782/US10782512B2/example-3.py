"""US10782512B2/example-3: zoom lens, 19 elements, 18.6 to 77.81 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d27, d32, d34
    1: (18.6, 2.01, 38.9, 2.336, 17.818, 1.4, 8.224, 1.244, 38.014181),
    2: (31.8, 2.01, None, 14.327, 10.066, 4.791, 4.833, 2.244, 45.605444),
    3: (77.81, 2.01, None, 34.805, 2.4, 8.625, 1.0, 4.244, 60.401828),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.75539e-05, -6.44055e-09, -1.64524e-10, 1.05588e-12, 6.1436e-16),
    23: (0.0, 5.80858e-06, -1.19924e-08, 0.0, 0.0, 0.0),
    30: (-18.9426, -7.47242e-06, 1.89731e-08, -3.85325e-10, 9.87434e-13, 0.0),
    34: (-0.5379, -7.86061e-07, 2.71115e-08, -2.30871e-10, 4.72584e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d27, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.52802, 1.8, (1.84666, 23.8)),  # 1
        (65.03652, 6.8, (1.59319, 67.9)),
        (-2500.0, 0.1, None),
        (52.64606, 4.4, (1.816, 46.6)),
        (143.14329, d5, None),  # 5
        (96.56216, 0.2, (1.56093, 36.6)),
        (60.0, 1.2, (1.804, 46.6)),
        (14.83792, 6.143, None),
        (-27.0, 1.0, (1.816, 46.6)),
        (44.96605, 0.853, None),  # 10
        (43.56313, 4.5, (1.84666, 23.8)),
        (-24.56322, 0.812, None),
        (-18.65534, 1.0, (1.883, 40.7)),
        (-61.97483, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (159.25973, 3.913, (1.58913, 61.2)),
        (-34.07018, 0.15, None),
        (47.41744, 5.31, (1.57479, 62.2)),
        (-36.74413, 1.1, (1.902, 25.3)),
        (-177.06283, 0.1, None),  # 20
        (62.88551, 3.778, (1.49782, 82.6)),
        (-66.42221, d22, None),
        (-41.7087, 0.8, (1.7905, 45)),
        (42.89444, 2.1, (1.902, 25.3)),
        (-2019.6715, 3.0, None),  # 25
        (-26.60428, 1.0, (1.72916, 54.6)),
        (-53.45527, d27, None),
        (1984.711, 4.8, (1.50514, 74)),
        (-25.1423, 0.1, None),
        (64.22325, 5.5, (1.49782, 82.6)),  # 30
        (-26.83334, 1.2, (1.88202, 37.2)),
        (-326.49263, d32, None),
        (-64.59872, 3.428, (1.49782, 82.6)),
        (-25.07133, d34, None),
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
