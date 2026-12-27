"""US8659836B2/embodiment-4: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.83. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4902, 3.64068, 40.616, 15.8208, 1.6009, 6.286, 14.198999),
    2: (24.2344, 5.30433, None, 6.4045, 5.8264, 7.759, 14.198763),
    3: (40.5309, 5.8251, None, 0.6, 12.7994, 9.2102, 14.197883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 4.16056e-06, -5.19146e-08, 2.99935e-10),
    2: (0.0, -4.50536e-05, 5.14644e-06, -2.73697e-08, 2.08043e-10),
    5: (0.0, -1e-04, -1.87047e-06, 7.02474e-08, -1.76181e-09),
    6: (0.0, -7.06022e-05, -1.97528e-06, 5.82696e-08, -1.4958e-09),
    7: (0.0, -3.76443e-05, 1.12426e-06, -6.60393e-08, 1.08363e-09),
    8: (0.0, 6.26144e-05, 8.45642e-07, -6.35933e-08, 1.10605e-09),
    15: (0.0, 0.0, 9.63824e-06, -8.65166e-07, 2.00803e-08),
    16: (0.0, 1.35913e-05, 9.74296e-06, -9.11387e-07, 2.01414e-08),
    17: (0.0, 4.52883e-07, 5.0064e-07, -2.2373e-09, -3.3721e-11),
    18: (0.0, -2.00066e-05, 1.79875e-07, 3.90277e-09, -6.4218e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.8122, 0.8, (1.88202, 37.2)),  # 1
        (10.3174, 5.4366, None),
        (-14.5742, 0.5, (1.59282, 68.6)),
        (-1000.0, 0.2, None),
        (19.1724, 1.0647, (2.10205, 16.8)),  # 5
        (28.585, d6, None),
        (12.2782, 2.0178, (1.772, 50)),
        (-182.3351, 1.0, None),
        (0.0, 2.0, None),  # 9: stop
        (22.896, 0.4, (1.90366, 31.3)),  # 10
        (7.4339, 3.572, (1.497, 81.6)),
        (-21.8743, 1.5107, None),
        (37.785, 1.2, (1.56732, 42.8)),
        (1586.5421, d14, None),
        (-1000.0, 0.4, (1.772, 50)),  # 15
        (11.48, d16, None),
        (48.7245, 3.2603, (1.772, 50)),
        (-47.9306, d18, None),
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
