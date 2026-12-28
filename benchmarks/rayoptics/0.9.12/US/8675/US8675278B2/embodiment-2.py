"""US8675278B2/embodiment-2: zoom lens, 12 elements, 4.3 to 81 mm, f/3.6 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d24, d28
    1: (4.3, 3.6, 45.5, 0.3, 16.091, 5.322, 4.218, 0.589227),
    2: (19.0, 5.1, 11.5, 15.673, 4.829, 8.344, 10.574, 0.58976),
    3: (81.0, 6.0, 2.9, 27.842, 0.9, 18.769, 2.18, 0.587239),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.412e-05, -3.369e-06, -1.196e-07, -2.525e-09),
    12: (0.0, -1.891e-04, -1.545e-06, -2.66e-07, 0.0),
    14: (-1.0, -6.681e-05, 1.573e-05, -2.463e-06, -8.772e-08),
    15: (0.0, 1.404e-05, 2.323e-05, -3.687e-06, 0.0),
    21: (0.0, -1.759e-04, 3.094e-05, -2.478e-06, 6.587e-08),
    22: (0.0, 9.488e-04, -5.478e-05, -1.253e-06, 7.19e-08),
    23: (0.0, 1.048e-03, -7.612e-05, 1.25e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.562, 0.85, (2.001, 29.1)),  # 1
        (27.073, 0.25, None),
        (28.703, 3.2, (1.4586, 90.2)),
        (-397.212, 0.1, None),
        (24.461, 2.75, (1.59282, 68.6)),  # 5
        (152.531, d6, None),
        (192.68, 0.7, (1.83481, 42.7)),
        (5.175, 2.6, None),
        (-32.628, 0.7, (1.755, 52.3)),
        (7.453, 0.1, None),  # 10
        (7.353, 1.92, (1.82115, 24.1)),
        (-1000.0, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (7.563, 1.28, (1.55332, 71.7)),
        (-56.223, 0.1, None),  # 15
        (6.985, 1.6, (1.48749, 70.4)),
        (-17.726, 0.65, (2.00069, 25.5)),
        (-39.42, 0.1, None),
        (7.924, 0.6, (1.91082, 35.2)),
        (4.195, d20, None),  # 20
        (13.29, 2.46, (1.54358, 55.7)),
        (-12.965, 0.1, None),
        (-11.488, 0.7, (1.60641, 27.2)),
        (-46.28, d24, None),
        (0.0, 0.3, (1.5168, 64.2)),  # 25
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d28, None),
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
