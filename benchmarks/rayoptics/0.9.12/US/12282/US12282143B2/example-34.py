"""US12282143B2/example-34: zoom lens, 19 elements, 28.85 to 97.02 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d26
    1: (28.85, 4.12, 43.5, 0.97, 39.6, 2.44, 33.63),
    2: (97.02, 4.12, None, 39.64, 0.93, 24.06, 12.01),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.6937099e-06, -2.80543e-09, -2.5042972e-12, 1.4066224e-14, -6.1048636e-18, -1.0250522e-21, 7.1309753e-25, -5.9333216e-26, 7.55667e-29),
    9: (0.0, -3.2054292e-06, 8.6676393e-09, -1.2552508e-10, 4.6855251e-13, 3.7612117e-16, -8.9337217e-18, -1.0199336e-21, 1.7315969e-22, -3.6410576e-25),
    17: (0.0, -2.7534993e-06, 5.5986464e-09, -9.8530832e-12, -5.4366065e-15, 1.0223191e-16, 4.7555087e-20, -1.6705694e-21, 5.1286109e-25, -5.0374002e-27),
    18: (0.0, 6.2334568e-06, 5.1095795e-09, -7.5088305e-12, 2.3526395e-14, 9.6399415e-18, -2.6682454e-19, -2.4231195e-22, -1.3634129e-24, -3.0189178e-27),
    27: (0.0, 1.6344722e-07, 4.2029932e-09, 1.3301871e-12, 3.2732065e-14, -1.5611975e-17, 4.6916489e-20, -2.9687792e-22, 1.6972523e-25, -3.5757593e-28),
    28: (0.0, 1.4568767e-06, 1.3031004e-09, 7.9556885e-12, -3.3794536e-16, 4.1070235e-17, -3.623158e-24, -1.4491048e-26, -5.0548493e-25, 7.301679e-29),
}  # fmt: skip


def rows(d7, d15, d21, d26):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-386.9472, 3.1005, (1.85883, 30)),  # 1
        (139.5255, 13.1115, (1.6956, 59.05)),
        (-221.5063, 0.0307, None),
        (155.8389, 4.1285, (1.6956, 59.05)),
        (325.3467, 0.0309, None),  # 5
        (83.9579, 6.5774, (1.90043, 37.37)),
        (179.581, d7, None),
        (241.6913, 2.5009, (1.85135, 40.1)),
        (21.1744, 14.4191, None),
        (-24.8555, 1.4991, (1.6956, 59.05)),  # 10
        (378.0824, 4.467, (1.51823, 58.9)),
        (-36.2246, 1.5091, (1.5941, 60.47)),
        (258.706, 0.1037, None),
        (130.0109, 5.1085, (1.5927, 35.27)),
        (-37.0828, d15, None),  # 15
        (0.0, 1.0004, None),  # 16: stop
        (39.6751, 6.3084, (1.4971, 81.56)),
        (-88.61, 3.6951, None),
        (64.0096, 1.3492, (1.9165, 31.6)),
        (30.7853, 11.351, (1.497, 81.61)),  # 20
        (-39.306, d21, None),
        (-75.1018, 1.0, (1.6567, 62.28)),
        (22.5255, 5.1668, (1.5927, 35.27)),
        (-48.7623, 0.0304, None),
        (-92.9419, 1.0002, (1.6956, 59.05)),  # 25
        (50.36, d26, None),
        (-158.1122, 4.8145, (1.58313, 59.38)),
        (-41.9953, 0.03, None),
        (212.2457, 9.4372, (1.497, 81.61)),
        (-29.8588, 0.7668, None),  # 30
        (-28.028, 1.8008, (1.9165, 31.6)),
        (149.1364, 1.4972, None),
        (133.0388, 11.5272, (1.5941, 60.47)),
        (-36.86, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.05)),  # 35
        (0.0, 39.3027, None),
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
