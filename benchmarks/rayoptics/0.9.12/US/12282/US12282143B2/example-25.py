"""US12282143B2/example-25: zoom lens, 20 elements, 28.84 to 97 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d24, d29
    1: (28.84, 4.12, 44.8, 1.23, 44.25, 0.95, 30.78),
    2: (97.0, 4.12, None, 43.21, 2.26, 19.92, 11.82),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.4938083e-06, -2.7159227e-09, -2.5293157e-12, 1.405509e-14, -6.1090014e-18, -1.1156306e-21, 7.2255957e-25, -5.9215967e-26, 7.1289524e-29),
    9: (0.0, -2.9447638e-06, 8.422062e-09, -1.2459327e-10, 4.691995e-13, 3.7618871e-16, -8.9305584e-18, -1.2926208e-21, 1.7316469e-22, -3.6409161e-25),
    20: (0.0, -2.7131748e-06, 5.9844014e-09, -8.8885061e-12, -1.0052722e-14, 1.0111396e-16, 4.7560759e-20, -1.9991331e-21, 5.141443e-25, -5.0438286e-27),
    21: (0.0, 7.5015272e-06, 5.3683935e-09, -7.2648136e-12, 2.9478629e-14, -1.804109e-17, -4.1862022e-19, -5.0272632e-23, -1.3497349e-24, -3.0289242e-27),
    30: (0.0, -1.3405455e-07, 4.1320981e-09, 8.5207972e-13, 3.3036836e-14, -9.9855894e-18, 4.6920347e-20, -3.2478491e-22, 1.6970217e-25, -3.4317616e-28),
    31: (0.0, 7.2600575e-07, 1.2712771e-09, 7.4506901e-12, -2.8972094e-16, 3.7827997e-17, 9.2927339e-25, -1.5186085e-26, -4.6439676e-25, 7.5400858e-29),
}  # fmt: skip


def rows(d7, d18, d24, d29):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1817.3751, 3.1003, (1.79578, 27.95)),  # 1
        (137.2669, 13.7818, (1.5163, 77.43)),
        (-298.9311, 0.0301, None),
        (166.7631, 5.465, (1.73043, 54.96)),
        (621.4631, 0.03, None),  # 5
        (85.719, 5.9841, (1.8925, 38.75)),
        (164.3154, d7, None),
        (501.674, 2.5, (1.85135, 40.1)),
        (22.9377, 14.9937, None),
        (-25.533, 1.5007, (1.6956, 59.05)),  # 10
        (486.7567, 0.6985, None),
        (-282.2911, 4.0304, (1.87679, 39.07)),
        (-36.8796, 1.51, (1.51671, 77.43)),
        (141.4185, 0.0303, None),
        (88.0016, 3.9385, (1.75244, 48.83)),  # 15
        (-77.7764, 0.031, None),
        (144.862, 1.5, (1.51711, 77.37)),
        (93.5648, d18, None),
        (0.0, 0.2003, None),  # 19: stop
        (37.2524, 6.6598, (1.4971, 81.56)),  # 20
        (-80.0589, 5.4544, None),
        (65.7883, 1.35, (1.91486, 32.59)),
        (29.7753, 8.7229, (1.497, 81.61)),
        (-38.5577, d24, None),
        (-89.4705, 1.0008, (1.7093, 56.04)),  # 25
        (21.2119, 5.2241, (1.65174, 33.67)),
        (-52.2354, 0.03, None),
        (-96.0761, 1.0003, (1.82502, 45.5)),
        (60.0408, d29, None),
        (-87.3465, 3.7262, (1.58313, 59.38)),  # 30
        (-40.1837, 0.03, None),
        (137.2371, 8.6453, (1.57644, 68.24)),
        (-32.6553, 1.167, None),
        (-29.4461, 1.8004, (1.92289, 32.06)),
        (160.5267, 3.2627, None),  # 35
        (100.2148, 11.0965, (1.5163, 77.49)),
        (-41.2752, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.05)),
        (0.0, 31.8347, None),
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
