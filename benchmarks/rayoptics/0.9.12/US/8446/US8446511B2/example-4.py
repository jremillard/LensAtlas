"""US8446511B2/example-4: zoom lens, 11 elements, 14.28 to 40.648 mm, f/3.62 to 5.76. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d18, d21
    1: (14.2799, 3.6168, 40.65, 0.62682, 26.61258, 9.53901, 1.87659, 13.05636),
    2: (24.23676, 3.7115, None, 12.15692, 4.23361, 15.13554, 0.7892, 20.08762),
    3: (40.6478, 5.7579, None, 17.7709, 3.5032, 1.38514, 1.96342, 27.28711),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.2138e-05, -2.0543e-08, 4.2477e-10, 0.0),
    11: (0.0, -5.6167e-06, 2.7152e-07, -6.8425e-09, 4.1818e-11),
    13: (0.0, -9.4955e-09, -1.9916e-07, 5.9709e-09, 0.0),
    14: (0.0, 7.6263e-05, -4.0382e-07, 9.1001e-09, 0.0),
    21: (0.0, 1.5568e-06, -2.3766e-08, 4.9965e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.9659, 1.5, (1.94595, 17.98)),  # 1
        (66.4601, 4.5, (1.6968, 55.53)),
        (-428.6745, d3, None),
        (-364.1506, 1.2, (1.7859, 44.2)),
        (14.9636, 5.0888, None),  # 5
        (78.2509, 1.1, (1.6935, 53.2)),
        (25.3889, 1.9268, None),
        (24.5062, 3.5, (1.84666, 23.78)),
        (98.7596, d9, None),
        (0.0, d10, None),  # 10: stop
        (19.8482, 3.2676, (1.497, 81.54)),
        (259.8129, 3.9935, None),
        (18.9961, 5.1811, (1.76802, 49.24)),
        (-78.3736, 0.4461, None),
        (99.096, 1.0701, (1.92286, 20.88)),  # 15
        (16.4313, 3.9836, None),
        (-1887.2477, 2.2, (1.71999, 50.23)),
        (-29.1973, d18, None),
        (33.6509, 1.0, (1.7725, 49.6)),
        (13.4328, 1.0, (1.63296, 24.01)),  # 20
        (18.8235, d21, None),
        (0.0, 4.2, (1.51633, 64.14)),
        (0.0, 1.9417, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
