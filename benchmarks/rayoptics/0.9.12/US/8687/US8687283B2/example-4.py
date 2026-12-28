"""US8687283B2/example-4: zoom lens, 13 elements, 5.18 to 77.84 mm, f/3.07 to 6.58. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d23, d25, d27
    1: (5.18, 3.07, 33.66, 0.54, 1.07, 14.41, 0.87, 7.9, 6.89),
    2: (22.15, 4.72, 8.85, 8.93, 2.0, 1.72, 12.62, 3.75, 11.07),
    3: (77.84, 6.58, 2.54, 15.47, 0.8, 0.3, 15.23, 12.2, 2.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.307667, -1.86268e-04, -1.07618e-05, 1.68517e-07, -1.2473e-08),
    16: (-0.459926, -1.01592e-04, -7.23915e-07, -2.32649e-08, 0.0),
    17: (7.16199, 1.91526e-04, 0.0, 0.0, 0.0),
    26: (0.0, -1.27346e-04, -2.39191e-07, -4.25156e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d23, d25, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.988, 1.1, (1.84666, 23.8)),  # 1
        (18.954, 4.32, (1.497, 81.5)),
        (276.484, 0.1, None),
        (19.958, 3.05, (1.7725, 49.6)),
        (89.026, d5, None),  # 5
        (87.941, 1.05, (1.85135, 40.1)),
        (5.981, 2.95, None),
        (-11.812, 0.6, (1.883, 40.8)),
        (13.923, 0.1, None),
        (12.756, 1.96, (1.94595, 18)),  # 10
        (-28.527, 0.1, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, d13, None),
        (-10.778, 0.6, (1.744, 44.8)),
        (-17.122, d15, None),  # 15
        (9.035, 2.66, (1.55332, 71.7)),
        (-21.218, 1.0, None),
        (0.0, 1.0, None),  # 18: stop
        (11.057, 0.6, (1.84666, 23.8)),
        (7.134, 1.46, None),  # 20
        (15.755, 3.28, (1.51742, 52.4)),
        (-10.085, 0.6, (1.8061, 33.3)),
        (-20.239, d23, None),
        (-30.962, 0.7, (1.7725, 49.6)),
        (21.731, d25, None),  # 25
        (11.447, 3.37, (1.48749, 70.2)),
        (-17.876, d27, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.79, None),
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
