"""US10594944B2/embodiment-3: zoom lens, 18 elements, 24.7 to 114.99 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d29, d34
    1: (24.7, 4.12, 41.21, 2.52, 23.45, 2.0, 7.86, 37.88),
    2: (50.0, 4.12, 23.4, 22.24, 10.51, 5.77, 4.09, 46.94),
    3: (114.99, 4.12, 10.66, 43.51, 1.4, 8.86, 1.0, 61.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 9.75944e-06, -2.20135e-08, 4.80283e-11, 8.65193e-15),
    8: (0.0, -2.64921e-06, -3.44175e-08, 4.10905e-11, -5.13889e-13),
    22: (0.0, -1.27213e-05, 1.7192e-09, 1.78439e-11, 1.15123e-13),
    26: (0.0, -5.30386e-06, 1.17191e-08, 1.27946e-11, -1.04782e-13),
    30: (0.0, -6.9079e-06, 6.91316e-09, 2.46451e-11, -6.23289e-14),
}  # fmt: skip


def rows(d6, d14, d23, d29, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.65, None),  # 1
        (166.778, 1.8, (1.92286, 20.9)),
        (84.075, 8.06, (1.6968, 55.5)),
        (2992.036, 0.15, None),
        (52.903, 6.03, (1.7725, 49.6)),  # 5
        (95.507, d6, None),
        (108.805, 1.2, (1.854, 40.4)),
        (14.817, 7.71, None),
        (-31.872, 1.0, (1.91082, 35.3)),
        (74.348, 0.15, None),  # 10
        (46.576, 4.81, (1.89286, 20.4)),
        (-40.474, 1.33, None),
        (-21.744, 1.2, (1.90043, 37.4)),
        (-31.301, d14, None),
        (0.0, 0.0, None),  # 15
        (34.171, 3.45, (1.497, 81.5)),
        (276.967, 1.27, None),
        (0.0, 0.02, None),  # 18: stop
        (27.12, 1.3, (2.00069, 25.5)),
        (16.666, 8.59, (1.59522, 67.7)),  # 20
        (-83.122, 0.15, None),
        (70.781, 4.02, (1.58313, 59.4)),
        (-73.314, d23, None),
        (-52.048, 3.38, (1.84666, 23.9)),
        (-16.921, 0.8, (1.7725, 49.5)),  # 25
        (48.547, 2.91, None),
        (-74.465, 1.61, (1.738, 32.3)),
        (-49.815, 1.0, (1.6968, 55.5)),
        (575.566, d29, None),
        (94.645, 6.4, (1.58313, 59.4)),  # 30
        (-25.902, 0.15, None),
        (-155.181, 7.02, (1.53775, 74.7)),
        (-19.216, 2.0, (2.00069, 25.5)),
        (-48.362, d34, None),
        (0.0, 1.2, (1.51633, 64.1)),  # 35
        (0.0, 3.33, None),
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
