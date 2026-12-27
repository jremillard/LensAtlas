"""US10935772B2/table-19: zoom lens, 20 elements, 24.839 to 102.474 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d29, d32
    1: (24.839, 4.121, 41.981, 1.0, 38.216, 4.143, 1.179, 7.156),
    2: (59.958, 4.119, None, 20.275, 6.18, 3.278, 12.168, 14.643),
    3: (102.474, 4.12, None, 53.597, 1.36, 2.7, 13.313, 18.212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.5121e-07, 1.2475e-09, -1.8924e-11, 2.0318e-14, -9.3027e-18),
    12: (0.0, 3.4527e-05, -2.8731e-07, 2.1583e-09, -7.5699e-12, 1.1133e-14),
    13: (0.0, 1.8666e-05, -3.0289e-07, 2.0678e-09, -7.5735e-12, 1.0314e-14),
    16: (0.0, 1.3999e-05, -4.6523e-09, 4.5363e-11, -3.1634e-13, 9.7102e-16),
    20: (0.0, 2.6081e-06, -9.1362e-09, 6.1882e-11, -2.3937e-13, 3.9842e-16),
    32: (0.0, -4.4734e-06, 3.3579e-09, -4.848e-10, 4.0227e-12, -1.3728e-14),
}  # fmt: skip


def rows(d5, d13, d22, d29, d32):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (234.7666, 1.3, (2.00069, 25.46)),  # 1
        (138.4148, 5.791, (1.59282, 68.62)),
        (-680.0462, 0.2, None),
        (69.5724, 5.23, (1.59282, 68.62)),
        (161.1477, d5, None),  # 5
        (79.5439, 1.4, (1.86791, 41.5)),
        (16.1943, 8.9, None),
        (-318.2547, 0.8, (1.8745, 36.3)),
        (45.1827, 0.309, None),
        (51.2199, 8.66, (1.73426, 26.35)),  # 10
        (-25.6352, 0.451, None),
        (-20.9608, 1.2, (1.77115, 48.4)),
        (-64.5265, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (53.1982, 3.548, (1.6935, 53.18)),  # 15
        (-79.42, 1.52, None),
        (-266.2503, 0.8, (1.82595, 41.71)),
        (88.0772, 4.26, (1.59282, 68.62)),
        (-42.6289, 0.624, None),
        (-78.1987, 0.9, (1.74974, 49.75)),  # 20
        (60.1253, 2.368, (1.84666, 23.78)),
        (185.3061, d22, None),
        (47.5209, 5.193, (1.68881, 54.43)),
        (-55.0964, 0.2, None),
        (-327.0636, 0.8, (1.96229, 29.86)),  # 25
        (22.8885, 6.22, (1.497, 81.61)),
        (-77.0078, 0.35, None),
        (73.786, 5.02, (1.618, 63.39)),
        (-73.2609, d29, None),
        (-207.6716, 2.5, (1.80809, 22.76)),  # 30
        (-36.7222, 0.9, (1.6935, 53.18)),
        (22.164, d32, None),
        (52.718, 6.495, (1.59282, 68.62)),
        (-73.2205, 0.8, (1.69206, 30.32)),
        (-416.6667, 37.118, None),  # 35
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
