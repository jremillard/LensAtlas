"""US8203799B2/example-9: zoom lens, 12 elements, 5.025 to 47.897 mm, f/2.91 to 5.95. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d19
    1: (5.02526, 2.9056, 41.3, 0.2478, 11.11782, 5.56475, 1.8),
    2: (14.48273, 3.9846, 14.8, 6.73631, 4.3209, 6.02679, 6.37278),
    3: (47.89662, 5.95, 4.6, 12.97844, 0.7, 18.97111, 2.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.1969e-05, 2.0606e-07, -5.2198e-09, 3.9225e-11),
    6: (143.8251, 2.0897e-04, 8.2434e-06, -1.8399e-06, 1.0612e-07),
    7: (0.0, -3.4226e-03, 0.0, 0.0, 0.0),
    9: (-17.2097, 2.1402e-03, -1.6869e-04, 8.8842e-06, -2.1293e-07),
    13: (-0.0886, -1.0826e-03, 2.531e-05, -9.8053e-06, 6.5783e-07),
    14: (-15.2991, -2.1691e-04, 5.9357e-05, -1.2317e-05, 1.0601e-06),
    20: (0.0, -1.2881e-03, 1.4919e-04, -5.8995e-06, 9.344e-08),
}  # fmt: skip


def rows(d3, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.0356, 0.8, (1.94595, 17.98)),  # 1
        (12.6897, 3.2, (1.62263, 58.16)),
        (-250.1962, d3, None),
        (136.5974, 0.75, (1.883, 40.76)),
        (5.0272, 2.4, None),  # 5
        (-48.0566, 0.6, (1.53071, 55.69)),
        (4.5057, 0.6, (1.63387, 23.38)),
        (10.0, 0.6, (1.53071, 55.69)),
        (8.9701, 0.1, None),
        (8.1257, 1.3931, (1.8081, 22.76)),  # 10
        (15.9797, d11, None),
        (0.0, -0.3, None),  # 12: stop
        (4.6836, 1.6, (1.58313, 59.38)),
        (-12.8138, 0.1, None),
        (4.6438, 1.25, (1.6968, 55.53)),  # 15
        (10.2789, 0.3, (2.00069, 25.46)),
        (3.0745, d17, None),
        (12.5595, 1.4, (1.6968, 55.53)),
        (33.4445, d19, None),
        (-506.3573, 1.5, (1.53071, 55.69)),  # 20
        (-17.2681, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5565, None),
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
