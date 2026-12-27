"""US8379114B2/embodiment-2: zoom lens, 13 elements, 4.644 to 43.639 mm, f/3.22 to 6.13. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23, d25
    1: (4.6443, 3.22092, 42.0584, 0.3, 16.1182, 1.5052, 2.2602, 5.013, 0.782372),
    2: (14.2342, 4.84786, None, 7.7704, 5.8225, 8.5986, 3.0078, 4.265, 0.755339),
    3: (43.6394, 6.12992, None, 17.9496, 0.4933, 12.7301, 4.6579, 2.615, 0.759238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -9.72329e-04, 6.36526e-05, -1.99584e-06, 2.9258e-08, -1.63083e-10, 0.0),
    8: (0.0, -1.22093e-03, 2.19405e-05, 1.40953e-06, -3.56942e-08, -2.36435e-09, 0.0),
    9: (0.0, 5.93781e-05, -2.69846e-06, 3.46597e-07, -6.6223e-09, 0.0, 0.0),
    14: (0.0, -7.5487e-04, -1.40572e-05, -1.04531e-05, 2.38177e-06, -2.87275e-07, 1.38097e-08),
    15: (0.0, 5.09922e-04, -5.84241e-05, 5.40285e-06, -2.75892e-07, -1.85138e-08, 3.34187e-09),
    19: (0.0, 4.20574e-04, 8.24211e-05, -7.95809e-07, -2.5751e-07, 0.0, 0.0),
    20: (0.0, -2.19857e-04, 3.63458e-06, 4.00573e-07, -2.8232e-08, 0.0, 0.0),
    22: (0.0, 1.05194e-03, -7.57016e-05, 5.38661e-06, -1.94121e-07, 3.02762e-09, 0.0),
    23: (0.0, 1.08119e-03, -8.90636e-05, 5.62747e-06, -1.8001e-07, 2.44837e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.0789, 0.65, (1.84666, 23.8)),  # 1
        (19.2433, 0.01, (1.56732, 42.8)),
        (19.2433, 2.113, (1.497, 81.6)),
        (86.422, 0.15, None),
        (25.6773, 1.634, (1.7725, 49.6)),  # 5
        (106.7653, d6, None),
        (42.4671, 0.3, (1.84973, 40.6)),
        (5.2172, 3.241, None),
        (-15.2673, 0.4, (1.772, 50)),
        (76.3067, 0.15, None),  # 10
        (17.049, 1.1796, (1.94595, 18)),
        (-151.6666, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (5.0137, 2.0608, (1.51776, 69.9)),
        (-14.8338, 0.3108, None),  # 15
        (7.5419, 1.0875, (1.6968, 55.5)),
        (-62.3208, 0.01, (1.56732, 42.8)),
        (-62.3208, 0.3, (1.684, 31.3)),
        (3.9274, d19, None),
        (23.4199, 0.5, (1.684, 31.3)),  # 20
        (13.0822, d21, None),
        (16.9893, 1.6527, (1.58332, 59.1)),
        (-26.7284, d23, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
