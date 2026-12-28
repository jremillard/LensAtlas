"""US8760771B2/example-3: zoom lens, 15 elements, 18.59 to 131 mm, f/3.51 to 5.88. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d26, d28
    1: (18.59, 3.51, 36.31, 1.0, 7.85, 2.91, 23.69, 6.47, 35.699386),
    2: (50.0, 4.71, 15.28, 22.0, 6.05, 4.71, 7.04, 2.94, 55.359732),
    3: (131.0, 5.88, 5.95, 40.44, 1.52, 9.25, 1.05, 1.55, 72.697723),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, -3.32763e-05, 7.41615e-08, -3.14564e-09, 4.14055e-11, -2.46577e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (136.714, 1.9, (1.84666, 23.8)),
        (61.723, 8.41, (1.497, 81.5)),
        (-712.008, 0.15, None),
        (55.292, 6.38, (1.7725, 49.6)),  # 5
        (218.242, d6, None),
        (239.607, 1.45, (1.83481, 42.7)),
        (14.432, 7.38, None),
        (-44.308, 1.2, (1.7725, 49.6)),
        (71.255, 0.15, None),  # 10
        (30.488, 5.77, (1.84666, 23.8)),
        (-48.245, 1.1, (1.83481, 42.7)),
        (105.391, d13, None),
        (114.988, 2.94, (1.83481, 42.7)),
        (-38.856, d15, None),  # 15
        (-42.545, 0.7, (1.8061, 40.9)),
        (104.476, d17, None),
        (20.554, 3.7, (1.53996, 59.5)),
        (-92.362, 1.18, None),
        (0.0, 3.3, None),  # 20: stop
        (25.9, 4.34, (1.48749, 70.2)),
        (-21.604, 0.75, (1.84666, 23.8)),
        (-213.343, 3.09, None),
        (-46.278, 0.7, (1.762, 40.1)),
        (19.9, 2.11, (1.84666, 23.8)),  # 25
        (52.323, d26, None),
        (114.978, 3.14, (1.58313, 59.4)),
        (-31.788, d28, None),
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
