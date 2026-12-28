"""US8223224B2/embodiment-1: zoom lens, 28 elements, 4.5 to 63 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32, d53
    1: (4.5, 1.9, 50.71, 0.46, 41.48, 11.7, 7.89659),
    2: (16.83, 1.9, 18.1, 31.36, 7.43, 14.85, 7.893159),
    3: (63.0, 2.8, 4.99, 44.52, 8.07, 1.05, 7.909138),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, -1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (1.40399, 9.93207e-07, 7.52699e-07, 2.14919e-08, -4.30444e-10, -5.88837e-12, -3.69752e-13, -1.27999e-14, 9.22352e-16, -1.61555e-18, -2.33283e-19),
    13: (-5.7153, -8.98702e-07, 5.22731e-07, -9.12604e-09, 2.512e-10, 8.80536e-12, 3.97465e-13, -4.36901e-15, -2.87988e-16, -6.20847e-18, 2.93855e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (497.51526, 2.5, (1.7725, 49.5)),  # 1
        (32.09747, 15.34143, None),
        (117.40597, 1.85, (1.7725, 49.5)),
        (60.03632, 11.922, None),
        (-102.03281, 1.75, (1.7725, 49.5)),  # 5
        (302.83186, 0.15, None),
        (87.76084, 6.56957, (1.80515, 25.5)),
        (566.61117, 2.57475, None),
        (3483.26414, 7.13203, (1.603112, 60.64)),
        (-80.68906, 7.2667, None),  # 10
        (707.1557, 8.8974, (1.43875, 94.99)),
        (-63.28583, 1.65, (1.654115, 39.7)),
        (-134.59681, 0.15, None),
        (116.12008, 1.65, (1.88221, 23.78)),
        (63.42628, 11.85375, (1.43875, 94.99)),  # 15
        (-313.22558, 0.18, None),
        (217.69179, 12.10741, (1.496999, 81.54)),
        (-71.3291, 0.18, None),
        (82.77703, 8.50249, (1.5924, 68.3)),
        (-349.58745, d20, None),  # 20
        (28.05654, 0.75, (1.882997, 40.76)),
        (13.50815, 3.69929, None),
        (177.13253, 0.75, (1.834, 37.16)),
        (27.96059, 3.88668, None),
        (-30.52153, 5.09071, (1.784723, 25.68)),  # 25
        (-10.4434, 0.8, (1.882997, 40.76)),
        (-66.74005, 0.13706, None),
        (45.66845, 2.43724, (1.592701, 35.31)),
        (-107.03858, d29, None),
        (-26.74621, 0.75, (1.740999, 52.64)),  # 30
        (51.58216, 2.26114, (1.808095, 22.76)),
        (-182.39114, d32, None),
        (0.0, 1.4, None),  # 33: stop
        (542.88958, 3.08868, (1.72, 43.69)),
        (-60.67748, 0.15, None),  # 35
        (73.99391, 3.9077, (1.639999, 60.07)),
        (-96.76937, 0.22, None),
        (55.91255, 6.24462, (1.51633, 64.14)),
        (-41.37922, 1.0, (1.882997, 40.76)),
        (107.51631, 34.0, None),  # 40
        (71.70949, 5.19718, (1.567322, 42.8)),
        (-47.91739, 0.3, None),
        (-696.89119, 1.0, (1.882997, 40.76)),
        (21.68388, 6.16444, (1.51633, 64.14)),
        (-146.96232, 0.2, None),  # 45
        (34.21408, 7.74204, (1.51633, 64.14)),
        (-23.32121, 1.0, (1.882997, 40.76)),
        (82.17483, 0.87964, None),
        (45.55541, 6.21162, (1.51633, 64.14)),
        (-32.22841, 4.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.5168, 64.17)),
        (0.0, d53, None),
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
