"""US12461349B2/embodiment-7: zoom lens, 31 elements, 17.66 to 136.64 mm, f/3 to 4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 38

POSITIONS = {  # focal length, F-number, half field, d22, d29, d32, d37
    1: (17.66, 3.0, 39.97, 1.5, 15.14, 24.88, 17.03),
    2: (45.64, 3.0, 17.97, 24.6, 4.11, 21.39, 8.46),
    3: (136.64, 4.0, 6.18, 36.01, 6.87, 0.8, 14.87),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-41.799, -8.90337e-07, 7.71336e-07, -2.37087e-08, 2.11159e-09, -1.30814e-10, 6.63467e-12, -2.69487e-13, 8.24281e-15, -1.49215e-16, -2.15272e-19, 8.1763e-20, -1.79983e-21, 1.63673e-23, -5.22228e-26),
    10: (-2.88118, 3.70971e-08, 4.26088e-07, -1.07403e-09, 1.48912e-10, -9.76116e-12, 2.23551e-13, 9.01305e-15, -6.23258e-16, 1.22959e-17, -8.34857e-20, 0.0, 0.0, 0.0, 0.0),
    23: (-90.3038, 5.60546e-06, 6.40305e-06, 1.3875e-07, -8.44709e-08, 2.13193e-08, -3.03087e-09, 2.52289e-10, -1.27139e-11, 3.68735e-13, -4.69417e-15, 0.0, 0.0, 0.0, 0.0),
    33: (-0.0957934, -5.73777e-07, -2.57524e-06, 3.2029e-07, -1.11132e-07, 2.22547e-08, -2.84291e-09, 2.40487e-10, -1.29901e-11, 3.74561e-13, 6.38985e-17, -4.32081e-16, 1.78744e-17, -4.3245e-19, 5.58693e-21),
}  # fmt: skip


def rows(d22, d29, d32, d37):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (269.913, 2.8, (1.801, 35)),  # 1
        (44.227, 20.13, None),
        (637.931, 2.2, (1.801, 35)),
        (198.908, 12.51, None),
        (-81.215, 2.2, (1.63854, 55.4)),  # 5
        (621.767, 0.15, None),
        (197.445, 7.55, (1.95906, 17.5)),
        (-368.126, 2.21, None),
        (159.646, 15.97, (1.52841, 76.5)),
        (-100.236, 7.06, None),  # 10
        (202.217, 11.83, (1.497, 81.5)),
        (-153.261, 2.1, (1.8081, 22.8)),
        (-280.542, 0.2, None),
        (180.053, 2.1, (1.80518, 25.4)),
        (58.357, 16.93, (1.43875, 94.7)),  # 15
        (-286.222, 0.26, None),
        (209.722, 6.0, (1.43387, 95.1)),
        (-535.105, 0.2, None),
        (165.599, 6.37, (1.43387, 95.1)),
        (-787.673, 0.35, None),  # 20
        (125.301, 8.01, (1.76385, 48.5)),
        (-302.012, d22, None),
        (163.768, 1.25, (2.001, 29.1)),
        (22.882, 6.76, None),
        (-60.207, 0.9, (1.59522, 67.7)),  # 25
        (27.749, 8.23, (1.85478, 24.8)),
        (-48.303, 1.42, None),
        (-30.309, 0.9, (1.83481, 42.7)),
        (-135.789, d29, None),
        (-26.545, 0.9, (1.603, 65.4)),  # 30
        (76.676, 2.08, (1.85478, 24.8)),
        (-2342.425, d32, None),
        (51.486, 6.13, (1.90525, 35)),
        (-157.6, 0.2, None),
        (187.065, 1.2, (1.95375, 32.3)),  # 35
        (36.005, 6.85, (1.618, 63.3)),
        (626.612, d37, None),
        (0.0, 1.8, None),  # 38: stop
        (84.514, 1.8, (1.95375, 32.3)),
        (52.223, 5.25, (1.497, 81.5)),  # 40
        (-102.212, 6.75, None),
        (95.391, 7.56, (1.51633, 64.1)),
        (-41.847, 2.0, (1.8515, 40.8)),
        (119.42, 27.09, None),
        (52.73, 11.35, (1.43875, 94.7)),  # 45
        (-45.85, 4.2, None),
        (94.262, 10.55, (1.8081, 22.8)),
        (-27.214, 1.1, (2.001, 29.1)),
        (115.798, 1.0, None),
        (86.107, 8.95, (1.51742, 52.4)),  # 50
        (-26.907, 1.2, (1.90525, 35)),
        (61.542, 0.47, None),
        (38.944, 8.67, (1.51633, 64.1)),
        (-58.875, 44.14, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
