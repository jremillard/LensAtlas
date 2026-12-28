"""US9207438B2/example-3: zoom lens, 16 elements, 28.9 to 193.28 mm, f/3.6 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d23, d29
    1: (28.9, 3.6, 36.82, 1.06, 2.86, 26.98, 8.26, 38.0),
    2: (76.87, 5.27, 15.72, 23.02, 4.53, 12.08, 2.6, 66.95),
    3: (193.28, 5.88, 6.39, 48.69, 11.19, 2.52, 1.81, 76.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.32728e-06, 3.19088e-09, -1.82287e-11, 2.42134e-14),
    13: (0.0, 2.54686e-06, -1.85676e-10, -4.01493e-11, 4.1517e-13),
    21: (0.0, 4.17108e-06, -3.87287e-08, 4.75576e-10, -2.00405e-12),
    24: (0.0, -2.4589e-05, 5.88756e-08, -6.1008e-10, 2.33946e-12),
}  # fmt: skip


def rows(d5, d12, d14, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (114.376, 2.0, (1.84666, 23.9)),  # 1
        (67.281, 8.87, (1.497, 81.5)),
        (-9905.006, 0.16, None),
        (61.737, 6.85, (1.603, 65.4)),
        (282.71, d5, None),  # 5
        (1062.76, 0.08, (1.5164, 52.2)),
        (1138.379, 1.6, (1.816, 46.6)),
        (18.89, 6.86, None),
        (-61.304, 1.3, (1.816, 46.6)),
        (116.595, 0.16, None),  # 10
        (38.764, 5.62, (1.84666, 23.9)),
        (-48.808, d12, None),
        (-32.757, 1.0, (1.804, 46.6)),
        (342.032, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (62.34, 2.84, (1.6968, 55.5)),
        (-59.066, 0.16, None),
        (26.585, 4.72, (1.497, 81.5)),
        (-33.996, 0.9, (1.84666, 23.9)),
        (-8042.681, 3.35, None),  # 20
        (-116.75, 0.9, (1.8061, 40.9)),
        (23.589, 2.31, (1.84666, 23.9)),
        (70.619, d23, None),
        (86.149, 4.4, (1.58313, 59.4)),
        (-27.204, 8.29, None),  # 25
        (-3162.335, 1.1, (1.883, 40.8)),
        (35.096, 1.28, None),
        (51.894, 2.29, (1.603, 65.4)),
        (360.7, d29, None),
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
