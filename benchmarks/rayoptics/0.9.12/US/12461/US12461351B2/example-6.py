"""US12461351B2/example-6: zoom lens, 22 elements, 45.23 to 130.93 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (45.23, 2.28, 27.16, 1.49, 36.68, 4.01, 19.22),
    2: (70.57, 2.28, 18.2, 25.89, 11.42, 11.02, 13.07),
    3: (130.93, 2.28, 10.05, 52.41, 4.68, 2.9, 1.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.17356e-06, -2.93279e-11, -7.86095e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7672.555, 6.65, (1.58913, 61.1)),  # 1
        (-225.147, 0.2, None),
        (-767.344, 2.9, (1.6968, 55.5)),
        (198.409, 25.92, None),
        (-112.01, 2.35, (1.64, 60.1)),  # 5
        (123.22, 4.6, (1.84669, 23.9)),
        (353.607, 4.38, None),
        (5064.449, 7.51, (1.497, 81.5)),
        (-109.123, 0.3, None),
        (217.899, 2.3, (1.84669, 23.9)),  # 10
        (84.173, 12.63, (1.497, 81.5)),
        (-168.758, 3.49, None),
        (74.875, 8.75, (1.713, 53.9)),
        (392.574, d14, None),
        (-7053.255, 1.3, (1.53775, 74.7)),  # 15
        (43.049, 5.32, None),
        (-171.199, 1.2, (1.65412, 39.7)),
        (47.388, 4.43, (1.80808, 22.7)),
        (236.909, 4.09, None),
        (-55.824, 1.3, (1.56883, 56.4)),  # 20
        (-330.848, d21, None),
        (-74.569, 1.4, (1.43875, 94.7)),
        (1960.366, d23, None),
        (0.0, 1.42, None),  # 24: stop
        (87.533, 6.0, (1.8919, 37.1)),  # 25
        (-186.364, d26, None),
        (45.603, 6.39, (1.713, 53.9)),
        (278.988, 1.88, None),
        (104.458, 2.0, (1.85478, 24.8)),
        (28.971, 11.39, (1.43875, 94.7)),  # 30
        (-113.841, 3.61, None),
        (381.703, 7.57, (1.62041, 60.3)),
        (-33.958, 1.3, (1.8, 29.8)),
        (-178.262, 0.49, None),
        (114.848, 7.94, (1.89286, 20.4)),  # 35
        (-30.923, 1.2, (1.85025, 30.1)),
        (38.569, 10.34, None),
        (76.23, 3.33, (1.83481, 42.7)),
        (848.576, 52.91, None),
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
