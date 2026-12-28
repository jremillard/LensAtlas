"""US10594944B2/embodiment-1: zoom lens, 17 elements, 24.69 to 102.08 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d25, d31
    1: (24.69, 4.12, 41.23, 2.53, 21.85, 2.01, 11.5, 38.55),
    2: (49.9, 4.12, 23.44, 18.62, 9.58, 7.41, 6.1, 48.63),
    3: (102.08, 4.12, 11.97, 35.63, 2.78, 11.28, 2.22, 62.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.20558e-05, -6.2832e-08, 2.64843e-10, -6.26254e-13, 7.20141e-16),
    7: (0.0, 1.34983e-06, -1.01881e-07, 5.74225e-10, -5.51879e-12, 1.60555e-14),
    21: (0.0, -8.16725e-06, 7.80825e-09, 2.82746e-11, 6.09225e-14, 2.43222e-16),
    25: (0.0, -9.06418e-06, 2.95444e-09, 6.99562e-11, -3.74665e-13, 0.0),
    26: (0.0, -2.62853e-06, 1.20172e-08, -1.53772e-12, -7.72619e-15, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d25, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (178.434, 1.8, (1.84666, 23.9)),  # 1
        (68.215, 7.84, (1.72916, 54.7)),
        (751.188, 0.15, None),
        (50.147, 5.96, (1.7725, 49.6)),
        (104.481, d5, None),  # 5
        (115.979, 1.6, (1.85135, 40.1)),
        (14.222, 7.07, None),
        (-37.011, 1.1, (1.91082, 35.3)),
        (69.605, 0.15, None),
        (40.887, 4.5, (1.89286, 20.4)),  # 10
        (-40.887, 0.89, None),
        (-25.711, 1.1, (1.83481, 42.7)),
        (-73.036, d13, None),
        (0.0, 0.2, None),
        (45.063, 4.2, (1.59522, 67.7)),  # 15
        (-180.813, 3.15, None),
        (0.0, 0.2, None),  # 17: stop
        (30.571, 1.4, (2.00069, 25.5)),
        (16.729, 9.8, (1.63854, 55.4)),
        (-315.502, 0.2, None),  # 20
        (47.174, 4.9, (1.58313, 59.4)),
        (-62.428, d22, None),
        (-44.409, 3.65, (1.84666, 23.9)),
        (-16.518, 1.0, (1.76802, 49.2)),
        (37.556, d25, None),  # 25
        (46.372, 1.3, (1.8322, 40.1)),
        (24.151, 10.5, (1.53775, 74.7)),
        (-30.802, 0.2, None),
        (-123.196, 7.6, (1.48749, 70.2)),
        (-19.698, 1.6, (2.001, 29.1)),  # 30
        (-38.489, d31, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.69, None),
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
