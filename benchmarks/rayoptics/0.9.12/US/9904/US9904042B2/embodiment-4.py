"""US9904042B2/embodiment-4: zoom lens, 14 elements, 3.7 to 241.595 mm, f/3.4 to 6.73. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d24, d26, d28
    1: (3.7003, 3.40044, 47.874, 0.7, 38.0, 1.8, 4.0, 7.4855, 1.182872),
    2: (29.9025, 6.1847, None, 43.4264, 9.6915, 20.9317, 5.0, 2.54, 1.183956),
    3: (241.5946, 6.72954, None, 68.2003, 1.5, 15.1409, 36.3686, 1.0, 1.104136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.71891e-05, -1.5262e-07, -6.22383e-10, 3.42906e-12),
    9: (0.0, 1.28467e-05, -6.55779e-07, 3.18057e-08, -5.54881e-10),
    16: (-1.46742, 1.06548e-04, -3.95334e-07, 2.32214e-08, -3.07692e-10),
    17: (0.0, 9.6172e-05, -7.66559e-07, 2.05604e-08, -3.21656e-10),
    25: (0.0, -9.31931e-05, 5.33764e-06, -9.1896e-08, 2.42305e-09),
    26: (0.0, -2.1355e-05, 2.42195e-06, 1.65201e-07, -3.08081e-09),
}  # fmt: skip


def rows(d7, d14, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (183.9847, 1.7, (1.8061, 33.3)),  # 1
        (67.9243, 4.3818, (1.497, 81.6)),
        (-1488.0918, 0.2, None),
        (63.9644, 3.1062, (1.497, 81.6)),
        (338.345, 0.2, None),  # 5
        (62.143, 2.0657, (1.59282, 68.6)),
        (118.1606, d7, None),
        (110.1707, 1.0, (1.8042, 46.5)),
        (8.5524, 6.525, None),
        (-15.9777, 0.5, (1.834, 37.3)),  # 10
        (24.1224, 1.9483, (1.94595, 18)),
        (-130.5254, 0.2, None),
        (36.3269, 1.2672, (1.94595, 18)),
        (130.1599, d14, None),
        (0.0, 0.866, None),  # 15: stop
        (10.8189, 2.9826, (1.60602, 57.4)),
        (-64.5679, 1.4038, None),
        (25.9834, 2.0488, (1.497, 81.6)),
        (-41.8015, 0.5, (1.8061, 33.3)),
        (10.091, 0.7596, None),  # 20
        (16.2286, 2.6496, (1.497, 81.6)),
        (-15.9704, d22, None),
        (-96.5523, 1.0, (1.497, 81.6)),
        (18.4248, d24, None),
        (15.5915, 2.3633, (1.5441, 56.1)),  # 25
        (-28.6517, d26, None),
        (0.0, 1.0, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
