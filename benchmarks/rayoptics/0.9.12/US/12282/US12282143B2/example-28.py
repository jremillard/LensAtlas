"""US12282143B2/example-28: zoom lens, 19 elements, 28.84 to 97.01 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d16, d22, d27
    1: (28.84, 4.12, 44.3, 0.99, 39.49, 1.0, 34.18),
    2: (97.01, 4.12, None, 39.48, 1.01, 23.31, 11.87),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.652104e-06, -2.722527e-09, -2.5250983e-12, 1.4198027e-14, -6.0929417e-18, -1.0524517e-21, 7.1516774e-25, -5.9330421e-26, 7.5569402e-29),
    9: (0.0, -3.1097202e-06, 8.5287205e-09, -1.2468582e-10, 4.6827309e-13, 3.7623542e-16, -8.933795e-18, -1.0016862e-21, 1.7315901e-22, -3.6410592e-25),
    18: (0.0, -2.8805249e-06, 5.6230528e-09, -9.79754e-12, -5.499395e-15, 1.0592467e-16, 4.7556344e-20, -1.6339002e-21, 5.3442158e-25, -5.0374871e-27),
    19: (0.0, 6.2678659e-06, 5.1392239e-09, -7.6091641e-12, 2.3100868e-14, 5.3394749e-18, -2.3347093e-19, -2.0919666e-22, -1.3647213e-24, -3.0188006e-27),
    28: (0.0, 3.1948266e-07, 4.1275004e-09, 1.3337393e-12, 3.2178777e-14, -1.7256285e-17, 4.6936055e-20, -2.8794418e-22, 1.6940172e-25, -3.5738191e-28),
    29: (0.0, 1.221805e-06, 1.347578e-09, 7.8555421e-12, -4.4935894e-16, 4.0240676e-17, -2.1174243e-24, -9.9866011e-27, -4.9116607e-25, 7.7235415e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-373.2222, 3.0991, (1.85883, 30)),  # 1
        (158.5625, 13.3353, (1.5941, 60.47)),
        (-178.6503, 0.03, None),
        (134.3818, 4.38, (1.8485, 43.79)),
        (268.446, 0.0307, None),  # 5
        (73.7169, 6.0921, (1.8485, 43.79)),
        (130.8165, d7, None),
        (216.1336, 2.5003, (1.85135, 40.1)),
        (21.2509, 14.2206, None),
        (-25.4493, 1.729, (1.6956, 59.05)),  # 10
        (-2638.484, 0.7956, None),
        (-138.2937, 2.3554, (1.5927, 35.27)),
        (-53.6073, 1.4991, (1.4139, 100.82)),
        (87.2409, 0.1432, None),
        (76.9484, 5.6201, (1.56732, 42.84)),  # 15
        (-41.9532, d16, None),
        (0.0, 1.0191, None),  # 17: stop
        (38.854, 6.4619, (1.4971, 81.56)),
        (-82.984, 2.3786, None),
        (68.4076, 1.3491, (1.9165, 31.6)),  # 20
        (30.408, 13.1824, (1.497, 81.61)),
        (-38.5354, d22, None),
        (-74.1106, 0.9991, (1.6567, 62.28)),
        (22.5937, 5.1775, (1.5927, 35.27)),
        (-47.0109, 0.0304, None),  # 25
        (-77.8943, 1.0004, (1.6956, 59.05)),
        (58.9355, d27, None),
        (-158.572, 5.0461, (1.58313, 59.38)),
        (-41.2663, 0.0291, None),
        (201.964, 9.8389, (1.43875, 94.66)),  # 30
        (-29.0595, 0.7472, None),
        (-27.4603, 1.8008, (1.8061, 33.27)),
        (212.6213, 2.1805, None),
        (142.7835, 11.1168, (1.497, 81.61)),
        (-37.8382, 13.7468, None),  # 35
        (0.0, 4.9, (1.51633, 64.05)),
        (0.0, 39.2616, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
