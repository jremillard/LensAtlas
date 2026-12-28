"""US9857574B2/example-3: zoom lens, 13 elements, 9.501 to 87.808 mm, f/2.9 to 6.17. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23, d25
    1: (9.5013, 2.89957, 41.9975, 0.5, 21.1442, 2.1062, 4.921, 10.4047, 1.342995),
    2: (28.6531, 4.7184, 15.8108, 8.1372, 6.6667, 9.758, 13.8176, 8.8801, 1.354545),
    3: (87.8077, 6.17431, 5.2783, 27.1585, 1.0, 13.686, 20.7059, 2.5335, 1.248634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 1.51523e-06, 1.50964e-09, -1.29873e-11, 2.76658e-14, 0.0),
    5: (0.0, -3.53666e-05, 5.68006e-07, -3.57814e-09, 6.28382e-12, 0.0),
    6: (-0.458008, 2.00404e-05, 6.98882e-07, 1.94959e-09, 1.79084e-10, 0.0),
    12: (0.0, -3.50717e-05, -1.12679e-07, 6.64006e-08, -3.33344e-09, 6.00482e-11),
    13: (0.0, 7.23263e-05, -3.43532e-08, 7.8407e-08, -4.12426e-09, 7.74508e-11),
    20: (0.0, 1.0394e-04, -2.26979e-06, -1.27963e-08, -6.72859e-10, 0.0),
    21: (0.0, 1.63004e-04, -2.36966e-06, -4.56247e-08, -8.92935e-11, 0.0),
    22: (0.0, -8.29394e-06, 3.07234e-07, 4.54318e-09, -4.30909e-11, 0.0),
    23: (0.0, -2.81224e-06, -1.43064e-07, 1.20518e-08, -7.72138e-11, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.3847, 0.75, (1.92286, 20.9)),  # 1
        (23.2591, 0.01, (1.56732, 42.8)),
        (23.2591, 4.4032, (1.58575, 59.5)),
        (-440.0156, d4, None),
        (500.0, 0.7, (1.80755, 40.9)),  # 5
        (9.3872, 4.5144, None),
        (-19.4826, 0.5, (1.72916, 54.7)),
        (83.8434, 0.15, None),
        (25.8165, 1.3844, (1.94595, 18)),
        (-662.5136, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (10.5203, 2.2421, (1.80755, 40.9)),
        (214.3746, 0.2001, None),
        (10.291, 1.8182, (1.497, 81.6)),
        (41.0739, 0.01, (1.56732, 42.8)),  # 15
        (41.0739, 0.5, (1.80518, 25.5)),
        (7.2598, 1.5097, None),
        (27.9267, 1.6611, (1.48749, 70.4)),
        (-19.8568, d19, None),
        (91.2528, 0.55, (1.80755, 40.9)),  # 20
        (18.9776, d21, None),
        (184.4864, 3.3893, (1.5338, 55.6)),
        (-19.4571, d23, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
