"""US9989744B2/example-5: zoom lens, 16 elements, 10.3 to 97 mm, f/4.12 to 6.48. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d23, d28
    1: (10.3, 4.12, 43.07103, 2.28937, 13.12572, 6.29895, 2.43367, 6.60623, 13.448981),
    2: (50.00001, 5.81, None, 28.97477, 3.71901, 3.32684, 5.40578, 3.3, 30.805751),
    3: (96.99995, 6.48, None, 38.62002, 2.0, 1.4, 7.33262, 3.3, 31.84525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-21.0, 1.61374e-05, -2.79859e-08, -1.22068e-09, 0.0),
    24: (2.6281, -1.21377e-04, -7.10924e-07, 1.36403e-08, -4.10781e-10),
}  # fmt: skip


def rows(d5, d13, d14, d17, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (251.8446, 1.6, (1.95, 29.37)),  # 1
        (36.8495, 7.9, (1.49782, 82.57)),
        (-162.8867, 0.1, None),
        (41.6898, 5.75, (1.883, 40.66)),
        (7827.271, d5, None),  # 5
        (-808.8261, 1.0, (1.883, 40.66)),
        (9.5148, 3.6, None),
        (-15.5435, 1.0, (1.883, 40.66)),
        (143.0303, 0.1, None),
        (28.6318, 3.05, (1.80809, 22.74)),  # 10
        (-13.3111, 0.25, None),
        (-12.1771, 1.0, (1.83481, 42.73)),
        (-36.4394, d13, None),
        (0.0, d14, None),  # 14: stop
        (27.0772, 1.0, (2.00069, 25.46)),  # 15
        (15.7705, 2.5, (1.744, 44.8)),
        (-35.2142, d17, None),
        (12.6941, 2.95, (1.49782, 82.57)),
        (-24.8876, 1.0, (1.84666, 23.8)),
        (775.1758, 2.15, None),  # 20
        (-227.655, 1.0, (1.8061, 40.97)),
        (8.8217, 2.2, (1.84666, 23.8)),
        (19.584, d23, None),
        (15.0, 3.15, (1.58313, 59.42)),
        (-23.9888, 0.1, None),  # 25
        (-509.6518, 4.2, (1.58144, 40.98)),
        (-7.8594, 1.0, (1.954, 33.46)),
        (-200.0, d28, None),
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
