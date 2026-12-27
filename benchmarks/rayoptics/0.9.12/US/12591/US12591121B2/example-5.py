"""US12591121B2/example-5: zoom lens, 22 elements, 206 to 484.999 mm, f/5.15 to 6.48. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d29, d32, d36
    1: (206.0, 5.15, 5.84, 17.823, 50.844, 4.209, 2.5, 17.952, 60.539),
    2: (295.398, 5.364, None, 33.918, 30.221, 7.333, 5.537, 20.626, 56.231),
    3: (484.999, 6.482, None, 39.217, 1.0, 4.2, 16.148, 41.209, 52.093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (1.0, 1.59106e-06, 3.27161e-09, -1.06659e-11, 1.58785e-14),
}  # fmt: skip


def rows(d5, d13, d24, d29, d32, d36):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.63116, 11.5, (1.5186, 69.89)),  # 1
        (-6427.3971, 25.0, None),
        (94.39021, 9.5, (1.496997, 81.61)),
        (-2714.4275, 2.0, (1.79504, 28.69)),
        (157.60583, d5, None),  # 5
        (245.33581, 5.1, (1.89286, 20.36)),
        (-133.77042, 1.2, (1.603, 65.44)),
        (59.0733, 4.0, None),
        (68.83954, 5.2, (1.80809, 22.74)),
        (656.79367, 1.2, (1.903658, 31.32)),  # 10
        (81.34842, 6.418, None),
        (-78.39816, 1.2, (1.902, 25.26)),
        (196.81417, d13, None),
        (159.87776, 5.6, (1.437001, 95.1)),
        (-83.33381, 0.2, None),  # 15
        (84.94804, 4.7, (1.496997, 81.61)),
        (-137.07495, 0.2, None),
        (75.59916, 6.0, (1.487489, 70.44)),
        (-84.50304, 1.2, (1.903658, 31.32)),
        (250.83493, 23.715, None),  # 20
        (0.0, 10.0, None),  # 21: stop
        (-166.06414, 4.4, (1.854779, 24.8)),
        (-45.80045, 1.0, (1.618, 63.34)),
        (55.58065, d24, None),
        (54.57757, 4.0, (1.720467, 34.71)),  # 25
        (-130.35013, 0.2, None),
        (37.07653, 4.4, (1.6727, 32.19)),
        (-68.45113, 1.0, (1.86074, 23.08)),
        (39.45171, d29, None),
        (100.87591, 2.0, (1.68893, 31.16)),  # 30
        (-136.99706, 1.0, (1.83481, 42.73)),
        (35.15552, d32, None),
        (602.8964, 0.1, (1.56093, 36.64)),
        (291.73653, 1.0, (1.816, 46.59)),
        (37.17378, 7.0, (1.64769, 33.72)),  # 35
        (-105.27614, d36, None),
        (0.0, 1.6, (1.5168, 63.88)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl / 1.5168
    # From surface 36, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[35:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
