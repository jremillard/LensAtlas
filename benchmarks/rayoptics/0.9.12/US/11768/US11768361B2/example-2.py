"""US11768361B2/example-2: zoom lens, 20 elements, 24.72 to 280 mm, f/4.12 to 6.49. RayOptics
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
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d28, d31, d34
    1: (24.72, 4.12, 37.55, 1.38, 28.33, 16.88, 11.01, 5.06, 14.32),
    2: (87.89, 5.4, 13.83, 37.17, 12.7, 6.13, 7.37, 16.15, 43.02),
    3: (280.0, 6.49, 4.42, 73.03, 1.5, 1.86, 6.8, 27.63, 51.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -4.79661e-07, 1.44401e-07, 5.68696e-10, -2.79803e-13, -1.23021e-14),
    25: (0.0, 1.72868e-05, 1.42782e-07, 3.68424e-10, 2.17951e-12, -1.70751e-14),
}  # fmt: skip


def rows(d5, d12, d23, d28, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (143.617, 2.4, (1.90366, 31.3)),  # 1
        (83.786, 8.23, (1.497, 81.5)),
        (-602.682, 0.15, None),
        (80.922, 6.25, (1.497, 81.5)),
        (786.036, d5, None),  # 5
        (-2448.226, 1.75, (1.76385, 48.5)),
        (26.241, 5.61, None),
        (-76.263, 1.44, (1.62299, 58.2)),
        (29.07, 4.3, (1.89286, 20.4)),
        (599.552, 2.04, None),  # 10
        (-45.493, 1.2, (1.8515, 40.8)),
        (-249.022, d12, None),
        (36.811, 2.94, (1.91082, 35.3)),
        (-198.958, 1.5, None),
        (0.0, 0.4, None),  # 15: stop
        (34.864, 3.31, (1.6398, 34.5)),
        (-83.784, 1.0, (2.001, 29.1)),
        (34.81, 1.0, None),
        (33.613, 1.0, (2.00069, 25.5)),
        (21.338, 3.89, (1.56732, 42.8)),  # 20
        (-70.458, 1.69, None),
        (-31.23, 1.0, (2.00069, 25.5)),
        (-105.706, d23, None),
        (-51.413, 2.53, (1.58313, 59.4)),
        (-34.214, 0.28, None),  # 25
        (40.125, 1.3, (1.85478, 24.8)),
        (32.879, 8.78, (1.497, 81.5)),
        (-28.072, d28, None),
        (220.444, 4.74, (1.92286, 18.9)),
        (-48.49, 1.43, (1.90366, 31.3)),  # 30
        (33.02, d31, None),
        (242.194, 1.82, (1.53775, 74.7)),
        (60.0, 4.14, (1.84666, 23.8)),
        (130.522, d34, None),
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
