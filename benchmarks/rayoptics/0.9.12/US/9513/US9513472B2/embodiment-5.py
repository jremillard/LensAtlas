"""US9513472B2/embodiment-5: zoom lens, 17 elements, 4.64 to 103.103 mm, f/2.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27, d31
    1: (4.6397, 2.4999, 40.8521, 0.5, 37.8099, 1.5028, 5.9784, 1.4946, 0.855807),
    2: (21.8708, 2.49995, None, 28.8939, 8.059, 12.5243, 1.9974, 1.5609, 0.86428),
    3: (103.1029, 2.50039, None, 50.1417, 0.5, 3.5569, 18.9512, 1.4176, 0.844154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 8.4758e-06, 5.61846e-07, -3.06412e-09, 2.35805e-12, 8.30852e-15, 0.0),
    8: (0.0, 1.74688e-05, 5.6303e-07, 5.6104e-09, 8.64032e-11, -4.52816e-13, 0.0),
    16: (0.0, 2.33571e-06, -1.48478e-06, 1.19322e-07, -3.40533e-09, 4.2087e-11, -1.53813e-16),
    17: (0.0, 2.35366e-05, -3.04971e-06, 2.18616e-07, -6.2153e-09, 7.24108e-11, -5.87135e-16),
    22: (0.0, -1.10358e-04, -8.98389e-07, 5.50286e-08, -1.33718e-09, 0.0, 0.0),
    23: (0.0, 4.71055e-05, -5.88116e-07, 4.21873e-08, -1.17312e-09, 0.0, 0.0),
    26: (0.0, -2.09805e-04, 1.51149e-06, -1.97232e-07, 1.13403e-08, 0.0, 0.0),
    27: (0.0, 2.48914e-04, 5.18792e-06, -1.59195e-07, 1.22784e-08, 0.0, 0.0),
    28: (0.0, 1.19282e-03, -1.09455e-05, 6.11459e-07, -9.59011e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.1248, 1.4, (1.84666, 23.8)),  # 1
        (53.4199, 0.01, (1.56732, 42.8)),
        (53.4199, 7.137, (1.497, 81.6)),
        (-898.581, 0.15, None),
        (47.9977, 4.2962, (1.59282, 68.6)),  # 5
        (152.9339, d6, None),
        (85.1344, 0.7, (1.805, 41)),
        (14.1271, 6.7738, None),
        (-24.4763, 0.65, (1.7725, 49.6)),
        (12.4027, 0.01, (1.56732, 42.8)),  # 10
        (12.4027, 4.7468, (1.92286, 20.9)),
        (-38.1348, 1.1551, None),
        (-19.3338, 0.55, (1.84666, 23.8)),
        (-984.6263, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (14.6283, 2.9961, (1.58332, 59.1)),
        (-322.7336, 1.4034, None),
        (16.1462, 3.9537, (1.48749, 70.4)),
        (-13.2572, 0.01, (1.56732, 42.8)),
        (-13.2572, 0.8, (1.64769, 33.8)),  # 20
        (14.7644, 2.9, None),
        (13.3766, 3.472, (1.51776, 69.9)),
        (-25.0, d23, None),
        (60.1055, 0.5, (1.497, 81.6)),
        (14.8976, d25, None),  # 25
        (13.8194, 2.8439, (1.5441, 56.1)),
        (-12.4505, d27, None),
        (-10.8694, 1.09, (1.5441, 56.1)),
        (21.4462, 1.0, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
