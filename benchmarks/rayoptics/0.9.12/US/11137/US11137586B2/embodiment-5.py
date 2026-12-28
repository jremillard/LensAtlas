"""US11137586B2/embodiment-5: zoom lens, 30 elements, 8.4 to 923.99 mm, f/1.75 to 4.8. RayOptics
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
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d12, d22, d24, d31, d60
    1: (8.4, 1.75, 33.22, 3.21, 297.91, 1.5, 2.98, 13.894437),
    2: (100.0, 1.75, 3.15, 153.91, 97.46, 14.68, 39.55, 13.888344),
    3: (923.99, 4.8, 0.34, 191.2, 2.0, 1.7, 110.7, 13.876429),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (0.0, 3.73226e-07, -1.85656e-10, 2.84125e-12, -1.48139e-14, 3.9514e-17, -5.29683e-20, 2.77998e-23),
    24: (0.0, 1.81265e-07, -2.18673e-10, 4.54414e-13, -5.79004e-16, 4.19988e-19, -1.58916e-22, 2.42413e-26),
    27: (0.0, -1.75194e-07, -3.10471e-10, 6.47038e-13, -8.69621e-16, 6.59113e-19, -2.58923e-22, 4.0953e-26),
}  # fmt: skip


def rows(d12, d22, d24, d31, d60):
    """Surfaces 1 to 60: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1636.49852, 6.0, (1.83481, 42.74)),  # 1
        (368.42949, 1.8, None),
        (363.93351, 22.01304, (1.43387, 95.1)),
        (-1662.37602, 0.2, None),
        (772.41365, 15.74003, (1.43387, 95.1)),  # 5
        (-751.71544, 24.50618, None),
        (480.7943, 17.51537, (1.43387, 95.1)),
        (-1250.82948, 0.25, None),
        (275.11695, 19.73844, (1.43387, 95.1)),
        (5924.93473, 1.49615, None),  # 10
        (181.00928, 15.59409, (1.43875, 94.66)),
        (364.09501, d12, None),
        (2611.04787, 2.8, (1.90366, 31.32)),
        (62.46417, 3.6231, None),
        (-278.05117, 1.7, (2.001, 29.13)),  # 15
        (59.18261, 6.0762, None),
        (-72.99201, 1.72, (1.90043, 37.37)),
        (239.08076, 4.65, (1.808095, 22.76)),
        (-160.38629, 0.12, None),
        (154.80129, 9.69, (1.808095, 22.76)),  # 20
        (-36.03157, 1.7, (1.816, 46.62)),
        (11240.10571, d22, None),
        (257.78212, 10.2, (1.496999, 81.54)),
        (-152.211, d24, None),
        (81.78544, 15.0, (1.437, 95.1)),  # 25
        (-290.13783, 0.12, None),
        (649.13093, 5.7, (1.437, 95.1)),
        (-635.79082, 0.12, None),
        (101.78523, 2.02, (1.8, 29.84)),
        (50.62806, 17.0, (1.437, 95.1)),  # 30
        (-1065.41039, d31, None),
        (0.0, 5.21, None),  # 32: stop
        (-145.83445, 1.5, (1.772499, 49.6)),
        (40.64453, 0.12, None),
        (37.46411, 3.99, (1.805181, 25.42)),  # 35
        (274.92557, 3.03, None),
        (-62.87569, 1.5, (1.48749, 70.23)),
        (-331.93524, 6.31, None),
        (-119.7638, 1.8, (1.804, 46.58)),
        (79.048, 4.85, (1.805181, 25.42)),  # 40
        (227.22882, 1.68, None),
        (-105.5129, 3.5, (1.882997, 40.76)),
        (53.47768, 9.79, (1.54072, 47.23)),
        (-49.61881, 0.12, None),
        (59.36631, 14.27, (1.834807, 42.73)),  # 45
        (76.77071, 7.92, None),
        (1676.5876, 6.38, (1.729157, 54.68)),
        (-58.7491, 0.12, None),
        (1160.20334, 5.5, (1.95375, 32.32)),
        (41.9761, 1.21, None),  # 50
        (43.59972, 14.88, (1.568832, 56.36)),
        (-69.37111, 0.15, None),
        (57.0847, 5.79, (1.48749, 70.23)),
        (-65.79583, 3.47, (1.95375, 32.32)),
        (-136.35307, 0.25, None),  # 55
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 0.1, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),
        (0.0, d60, None),  # 60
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
