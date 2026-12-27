"""US12282143B2/example-20: zoom lens, 19 elements, 28.85 to 97.02 mm, f/4.12. RayOptics 0.9.12.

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
    1: (28.85, 4.12, 43.4, 1.05, 38.17, 0.8, 38.88),
    2: (97.02, 4.12, None, 37.64, 1.58, 25.82, 13.86),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.9577718e-06, -2.7241315e-09, -2.4942378e-12, 1.404944e-14, -6.0880202e-18, -1.019787e-21, 7.1233024e-25, -5.9332061e-26, 7.5569737e-29),
    9: (0.0, -3.6351804e-06, 8.5273828e-09, -1.2477156e-10, 4.6882677e-13, 3.7616904e-16, -8.9337531e-18, -9.914856e-22, 1.7323575e-22, -3.6405828e-25),
    18: (0.0, -2.6242252e-06, 5.6025731e-09, -9.7933326e-12, -5.2347555e-15, 1.0662143e-16, 4.7560362e-20, -1.6856701e-21, 5.3682701e-25, -5.0361155e-27),
    19: (0.0, 6.3898108e-06, 5.1354676e-09, -7.669734e-12, 2.2135917e-14, 3.814244e-18, -2.3372368e-19, -2.0148453e-22, -1.3759412e-24, -2.9986965e-27),
    28: (0.0, -4.8414521e-07, 4.1583951e-09, 1.44177e-12, 3.2715233e-14, -1.7873707e-17, 4.6925368e-20, -2.9487165e-22, 1.6936136e-25, -3.5363576e-28),
    29: (0.0, 9.2898699e-07, 1.3318428e-09, 7.715084e-12, -8.635773e-16, 4.0884916e-17, -2.6866561e-24, -1.5133836e-26, -4.9014144e-25, 7.5132809e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-295.8645, 3.1009, (1.85883, 30)),  # 1
        (201.8515, 11.9149, (1.5995, 65.57)),
        (-182.2352, 0.0283, None),
        (150.669, 5.6409, (1.8485, 43.79)),
        (671.9347, 0.0294, None),  # 5
        (72.1729, 6.139, (1.755, 52.34)),
        (129.4982, d7, None),
        (253.3357, 2.501, (1.85135, 40.1)),
        (20.9603, 14.0297, None),
        (-25.2063, 1.4991, (1.6956, 59.05)),  # 10
        (-9659.7341, 0.2683, None),
        (-366.6421, 3.1931, (1.6652, 47.31)),
        (-42.3095, 1.5107, (1.55332, 71.68)),
        (107.0984, 0.1748, None),
        (83.7483, 5.1765, (1.5927, 35.27)),  # 15
        (-47.3863, d16, None),
        (0.0, 2.2908, None),  # 17: stop
        (40.6322, 6.2682, (1.4971, 81.56)),
        (-75.3699, 4.6949, None),
        (70.6719, 1.3491, (1.9165, 31.6)),  # 20
        (31.3786, 11.4028, (1.497, 81.61)),
        (-38.6322, d22, None),
        (-89.0662, 1.1359, (1.6516, 58.62)),
        (20.4095, 5.29, (1.61293, 36.96)),
        (-53.4057, 0.0291, None),  # 25
        (-88.5682, 1.0009, (1.6968, 55.53)),
        (55.2966, d27, None),
        (-94.2868, 5.1786, (1.58313, 59.38)),
        (-41.1027, 0.0291, None),
        (152.7747, 9.9801, (1.53775, 74.7)),  # 30
        (-30.689, 0.2415, None),
        (-29.9662, 1.8003, (1.91082, 35.25)),
        (132.1922, 0.2339, None),
        (99.4568, 11.1453, (1.55332, 71.68)),
        (-41.0976, 13.7468, None),  # 35
        (0.0, 4.9, (1.51633, 64.14)),
        (0.0, 36.8663, None),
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
