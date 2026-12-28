"""US8976271B2/example-2: zoom lens, 18 elements, 15.5 to 82 mm, f/3.63 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d24, d31
    1: (15.5, 3.63, 41.39, 2.46, 21.12, 9.34, 35.54),
    2: (23.51, 4.12, 30.16, 11.06, 14.34, 7.19, 42.93),
    3: (54.07, 5.36, 14.18, 27.14, 5.61, 4.4, 60.27),
    4: (82.0, 5.85, 9.46, 35.19, 2.4, 3.81, 67.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.31871e-05, -7.17135e-08, -3.88476e-11, 8.49129e-13),
    22: (0.0, 1.07044e-06, 1.54939e-07, -4.61739e-09, 4.32218e-11),
    29: (0.0, 2.30287e-05, 8.82248e-09, -7.08911e-11, -9.36706e-14),
}  # fmt: skip


def rows(d5, d15, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.657, 1.9, (1.84666, 23.8)),  # 1
        (53.183, 6.88, (1.618, 63.4)),
        (523.832, 0.15, None),
        (46.041, 4.39, (1.804, 46.6)),
        (119.645, d5, None),  # 5
        (120.426, 0.05, (1.5164, 52.2)),
        (65.257, 1.2, (1.883, 40.8)),
        (11.378, 5.8, None),
        (-26.336, 0.9, (1.883, 40.8)),
        (35.376, 0.15, None),  # 10
        (26.235, 5.14, (1.8061, 33.3)),
        (-26.406, 0.81, None),
        (-17.56, 0.9, (1.7725, 49.6)),
        (113.521, 2.48, (1.80518, 25.4)),
        (-32.837, d15, None),  # 15
        (0.0, 0.63, None),  # 16: stop
        (28.653, 2.48, (1.62588, 35.7)),
        (-43.758, 0.15, None),
        (57.18, 2.82, (1.497, 81.5)),
        (-21.362, 0.9, (1.84666, 23.8)),  # 20
        (-185.81, 1.69, None),
        (-39.542, 1.1, (1.85135, 40.1)),
        (23.05, 1.97, (1.84666, 23.8)),
        (149.326, d24, None),
        (24.802, 6.39, (1.48749, 70.2)),  # 25
        (-27.011, 0.15, None),
        (54.663, 6.77, (1.48749, 70.2)),
        (-16.385, 1.6, (1.85006, 40.2)),
        (151.303, 1.33, None),
        (-74.814, 3.32, (1.48749, 70.2)),  # 30
        (-26.114, d31, None),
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
