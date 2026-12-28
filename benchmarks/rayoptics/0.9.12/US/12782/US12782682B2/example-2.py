"""US12782682B2/example-2: zoom lens, 14 elements, 17 to 27.16 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19, d22, d26, d27
    1: (17.0, 2.91, 50.485, 13.8, 12.86, 2.5, 2.83, 19.18, -0.003688),
    2: (19.96, 2.91, 46.945, 8.86, 9.97, 3.01, 2.96, 21.43, -0.001457),
    3: (27.16, 2.91, 38.475, 2.82, 3.61, 4.21, 3.27, 26.27, -0.044781),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.958217, 2.06497e-05, -1.93565e-08, 1.92414e-10, -4.33503e-13, 0.0),
    10: (0.0, -1.93546e-05, -6.61506e-08, 1.77187e-10, 3.85267e-12, -1.24481e-14),
    11: (0.0, -1.50613e-05, -6.49155e-08, 6.36811e-10, 0.0, 0.0),
    18: (0.0, -1.19051e-05, 1.82771e-08, -4.24299e-12, 0.0, 0.0),
    19: (0.0, 5.46437e-06, -6.71633e-08, 1.61367e-10, -3.24151e-12, 7.59986e-16),
    25: (0.0, -2.23802e-05, 2.26054e-07, -9.55307e-10, 1.49677e-12, 0.0),
    26: (0.0, -5.69546e-06, 1.8647e-07, -4.72863e-10, -8.10316e-13, 4.19372e-15),
}  # fmt: skip


def rows(d7, d9, d19, d22, d26, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (103.558, 1.4, (1.7676, 48.5)),  # 1
        (16.491, 0.2, (1.5392, 41.2)),
        (12.964, 10.14, None),
        (393.441, 1.3, (1.49845, 81.6)),
        (27.021, 0.3, None),  # 5
        (25.187, 4.3, (1.79535, 28.4)),
        (64.197, d7, None),
        (37.704, 1.88, (1.59666, 35.4)),
        (72.362, d9, None),
        (62.265, 2.43, (1.77173, 49.2)),  # 10
        (-521.292, 0.8, None),
        (-2139.696, 7.62, (1.48914, 70.4)),
        (128.774, 3.0, None),
        (0.0, 2.0, None),  # 14: stop
        (21.681, 1.0, (2.00912, 29.1)),  # 15
        (13.151, 6.86, (1.49845, 81.6)),
        (-82.252, 0.3, None),
        (32.296, 5.98, (1.49856, 81.6)),
        (-25.394, d19, None),
        (-51.784, 3.47, (1.95825, 18)),  # 20
        (-18.3, 1.0, (1.75453, 35.3)),
        (18.959, d22, None),
        (25.957, 7.87, (1.4381, 95.1)),
        (-29.2, 0.7, None),
        (-1106.155, 1.2, (1.85639, 40.1)),  # 25
        (55.767, d26, None),
        (0.0, d27, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
