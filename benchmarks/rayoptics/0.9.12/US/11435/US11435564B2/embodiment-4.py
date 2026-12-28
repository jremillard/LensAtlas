"""US11435564B2/embodiment-4: zoom lens, 23 elements, 28.85 to 68 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d23, d26, d29
    1: (28.85, 2.9, 36.87, 1.0, 28.42, 1.84, 14.97),
    2: (45.0, 2.9, 25.68, 23.79, 6.73, 8.54, 7.16),
    3: (68.0, 2.9, 17.65, 40.08, 2.0, 2.65, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 9.6385e-07, 1.93553e-11, -3.04028e-13, 2.71001e-16, -8.94254e-20),
    8: (0.0, 3.67188e-07, -6.33313e-11, -1.27078e-13, 9.05153e-17, -3.47009e-20),
    27: (0.0, -2.63332e-06, 3.61097e-11, -4.31261e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d23, d26, d29):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (185.535, 2.4, (1.801, 35)),  # 1
        (36.012, 16.19, None),
        (-93.441, 1.7, (1.58913, 61.1)),
        (91.972, 7.57, None),
        (98.483, 5.92, (1.89286, 20.4)),  # 5
        (-21241.641, 1.5, None),
        (390.664, 8.36, (1.53775, 74.7)),
        (-82.58, 0.5, None),
        (-85.289, 1.8, (1.84666, 23.8)),
        (-107.302, 9.09, None),  # 10
        (82.904, 2.0, (1.85478, 24.8)),
        (41.897, 11.24, (1.497, 81.5)),
        (3991.231, 0.27, None),
        (93.947, 8.68, (1.6516, 58.5)),
        (-116.76, d15, None),  # 15
        (82.747, 1.1, (1.83481, 42.7)),
        (28.816, 6.44, None),
        (-61.117, 1.0, (1.497, 81.5)),
        (123.53, 0.2, None),
        (45.043, 4.01, (2.001, 29.1)),  # 20
        (-568.712, 3.02, None),
        (-60.379, 1.0, (1.76385, 48.5)),
        (99.57, d23, None),
        (-157.832, 1.0, (1.834, 37.2)),
        (188.934, 1.68, (1.84666, 23.8)),  # 25
        (-1334.794, d26, None),
        (57.043, 4.16, (1.76385, 48.5)),
        (-236.133, 1.0, None),
        (0.0, d29, None),  # 29: stop
        (149.31, 3.79, (1.76385, 48.5)),  # 30
        (-85.676, 6.53, None),
        (64.45, 5.36, (1.51742, 52.4)),
        (-36.969, 1.2, (2.00069, 25.5)),
        (51.586, 7.86, None),
        (64.191, 6.82, (1.59522, 67.7)),  # 35
        (-41.263, 0.54, None),
        (-57.505, 1.2, (2.00069, 25.5)),
        (335.26, 5.09, (1.92286, 18.9)),
        (-45.741, 15.0, None),
        (-34.511, 3.64, (1.497, 81.5)),  # 40
        (-23.285, 1.1, (2.0033, 28.3)),
        (-40.855, 43.86, None),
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
