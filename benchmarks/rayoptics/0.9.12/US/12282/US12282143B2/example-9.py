"""US12282143B2/example-9: zoom lens, 16 elements, 18.529 to 116.733 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d24
    1: (18.529, 4.12, 41.0, 1.0, 30.045, 1.0, 10.481, 14.871),
    2: (116.733, 4.12, None, 30.109, 0.936, 14.184, 11.169, 0.998),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 8.028087e-05, 0.0, -2.1186734e-06, 0.0, 4.7338726e-08, 0.0, -7.9506542e-10, 0.0, 9.3942648e-12, 0.0, -7.4114726e-14, 0.0, 3.6780107e-16, 0.0, -1.0325627e-18, 0.0, 1.2467953e-21),
    7: (0.0, 6.8370318e-05, 0.0, -7.731366e-07, 0.0, -8.1101884e-08, 0.0, 5.9284678e-09, 0.0, -2.002865e-10, 0.0, 3.9024254e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.0, 1.4938268e-05, -3.0335298e-05, 1.6425369e-05, -4.0397219e-06, 2.4476415e-07, 9.0474133e-08, -1.6991654e-08, -2.4529111e-10, 3.0824068e-10, -2.3134492e-11, -7.8883425e-13, 1.6293485e-13, -5.4649447e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 5.5751227e-05, -1.4449697e-05, 1.0159914e-05, -3.9801925e-06, 8.7498628e-07, -8.8635106e-08, -2.9592354e-09, 2.0442552e-09, -2.8804638e-10, 2.5839612e-11, -1.8604732e-12, 9.7338752e-14, -2.4337292e-15, 0.0, 0.0, 0.0, 0.0),
    25: (0.0, 7.1344034e-06, 0.0, -3.0107945e-07, 0.0, 9.8317976e-09, 0.0, -9.2659149e-11, 0.0, -1.5864889e-12, 0.0, 4.8093313e-14, 0.0, -4.78217e-16, 0.0, 2.1668462e-18, 0.0, -3.7678006e-21),
    26: (0.0, 2.0402977e-05, 0.0, 2.4407657e-07, 0.0, -1.7520033e-08, 0.0, 6.4283664e-10, 0.0, -1.2422106e-11, 0.0, 1.3727808e-13, 0.0, -8.6375247e-16, 0.0, 2.8634944e-18, 0.0, -3.8547178e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22, d24):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.73825, 1.65, (1.89286, 20.36)),  # 1
        (46.74655, 8.22, (1.59283, 68.63)),
        (530.41718, 0.11, None),
        (44.2319, 4.949, (1.77535, 50.3)),
        (125.08658, d5, None),  # 5
        (568.83466, 1.2, (1.8061, 40.73)),
        (12.84453, 5.844, None),
        (-26.09379, 0.65, (1.77535, 50.3)),
        (49.4798, 0.12, None),
        (32.09731, 3.673, (1.84666, 23.79)),  # 10
        (-32.09731, 0.673, None),
        (-20.76607, 0.6, (1.88299, 40.78)),
        (-52.22422, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (22.64254, 3.744, (1.497, 81.54)),  # 15
        (-43.5786, 2.251, None),
        (33.53738, 0.8, (1.91082, 35.25)),
        (15.31103, 6.179, (1.53775, 74.7)),
        (-22.47761, d19, None),
        (-74.72993, 1.8, (1.902, 25.26)),  # 20
        (-22.44181, 0.61, (1.78799, 47.47)),
        (26.88762, d22, None),
        (-34.03432, 1.5, (1.51633, 64.14)),
        (-26.51784, d24, None),
        (-125.00476, 5.64, (1.58313, 59.46)),  # 25
        (-16.64435, 1.057, None),
        (-19.67997, 0.806, (2.00069, 25.43)),
        (-61.83884, 3.0, None),
        (66.57481, 4.4, (1.53172, 48.85)),
        (-63.07795, 12.906, None),  # 30
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 6.938, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
