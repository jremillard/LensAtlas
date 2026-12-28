"""US8456747B2/embodiment-6: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d11, d16, d20, d23
    1: (8.0, 1.9, 34.51, 1.5, 3.0, 43.08, 5.55),
    2: (16.24, 1.89, 18.71, 18.04, 3.89, 24.54, 6.67),
    3: (32.98, 1.9, 9.47, 30.06, 2.98, 11.59, 8.5),
    4: (56.07, 1.9, 5.6, 35.56, 3.01, 7.13, 7.43),
    5: (136.0, 2.4, 2.32, 40.82, 3.0, 8.69, 0.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (532.667, 5.10907e-05, -5.82064e-08, -1.88445e-10, 4.86527e-12),
}  # fmt: skip


def rows(d11, d16, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-384.654, 2.2, (1.801, 35)),  # 1
        (177.768, 0.96, None),
        (150.266, 2.2, (1.84666, 23.8)),
        (68.887, 12.73, (1.43875, 95)),
        (-271.439, 0.5, None),  # 5
        (240.88, 5.73, (1.43387, 95.1)),
        (-355.573, 5.2, None),
        (80.669, 9.44, (1.72916, 54.7)),
        (-535.143, 0.15, None),
        (52.417, 5.53, (1.788, 47.4)),  # 10
        (103.504, d11, None),
        (-363.524, 1.0, (1.816, 46.6)),
        (15.116, 4.54, None),
        (-19.231, 2.07, (1.801, 35)),
        (-15.608, 0.75, (1.883, 40.8)),  # 15
        (22.501, d16, None),
        (37.854, 4.08, (1.72825, 28.5)),
        (-19.985, 1.0, None),
        (-15.202, 0.75, (1.816, 46.6)),
        (-19.758, d20, None),  # 20
        (-24.016, 0.75, (1.755, 52.3)),
        (42.769, 2.73, (1.84666, 23.8)),
        (-310.491, d23, None),
        (0.0, 1.34, None),  # 24: stop
        (288.365, 4.17, (1.67003, 47.2)),  # 25
        (-40.337, 0.2, None),
        (54.495, 4.95, (1.48749, 70.2)),
        (-59.275, 0.15, None),
        (-967.901, 4.91, (1.50127, 56.5)),
        (-30.408, 1.2, (1.883, 40.8)),  # 30
        (-183.466, 33.0, None),
        (34.937, 5.66, (1.497, 81.5)),
        (-52.877, 0.67, None),
        (-84.784, 1.4, (1.883, 40.8)),
        (17.426, 7.6, (1.50127, 56.5)),  # 35
        (-56.188, 2.12, None),
        (36.394, 8.21, (1.50127, 56.5)),
        (-22.337, 1.4, (1.883, 40.8)),
        (309.097, 1.32, None),
        (121.731, 6.74, (1.51742, 52.4)),  # 40
        (-23.496, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 7.52, None),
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
