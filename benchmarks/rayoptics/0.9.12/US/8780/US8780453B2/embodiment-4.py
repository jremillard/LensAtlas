"""US8780453B2/embodiment-4: zoom lens, 23 elements, 6.75 to 108 mm, f/1.8 to 2.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d12, d21, d24, d45
    1: (6.75, 1.8, 39.17, 0.6, 52.98, 2.1, 7.888472),
    2: (27.41, 1.8, 11.35, 34.88, 13.49, 7.32, 7.895908),
    3: (108.0, 2.08, 2.92, 49.15, 4.3, 2.23, 7.931653),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    13: (-96.9484, -1.04326e-05, 2.46569e-05, 2.14291e-07, -7.14936e-08, -2.42573e-09, 3.51212e-10, 3.392e-11, -2.49953e-12, -1.38138e-13, 9.23189e-15),
}  # fmt: skip


def rows(d12, d21, d24, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-305.80227, 3.0, (1.834, 37.16)),  # 1
        (97.38724, 12.14272, None),
        (303.55135, 3.0, (1.805181, 25.42)),
        (105.97483, 0.0, None),
        (105.97483, 14.98271, (1.76823, 72.21)),  # 5
        (-203.99407, 6.04162, None),
        (243.41972, 4.93805, (1.48749, 70.23)),
        (-3971.64714, 4.90452, None),
        (106.09071, 12.27443, (1.48749, 70.23)),
        (-187.61375, 0.135, None),  # 10
        (60.87268, 6.86142, (1.729157, 54.68)),
        (152.82683, d12, None),
        (144.04329, 0.7, (1.882997, 40.76)),
        (13.51307, 6.02729, None),
        (-187.50562, 7.14242, (1.808095, 22.76)),  # 15
        (-12.13544, 0.7, (1.882997, 40.76)),
        (79.84813, 0.40813, None),
        (26.33299, 5.02011, (1.567322, 42.8)),
        (-30.82814, 1.01102, None),
        (-24.24172, 0.7, (1.882997, 40.76)),  # 20
        (-124.8041, d21, None),
        (-26.83081, 0.7, (1.743198, 49.34)),
        (47.05009, 3.54134, (1.84666, 23.78)),
        (-733.95031, d24, None),
        (0.0, 1.3, None),  # 25: stop
        (-128.8095, 4.94607, (1.658441, 50.88)),
        (-33.60356, 0.15, None),
        (56.58635, 3.94962, (1.517417, 52.43)),
        (-701.01436, 0.15, None),
        (74.2477, 6.46465, (1.522494, 59.84)),  # 30
        (-35.43199, 1.8, (1.834807, 42.71)),
        (-207.78917, 25.0, None),
        (55.51415, 6.23288, (1.517417, 52.43)),
        (-43.90878, 1.02297, None),
        (-62.45415, 1.8, (1.834807, 42.71)),  # 35
        (27.46229, 7.23161, (1.51633, 64.14)),
        (-43.00893, 2.99922, None),
        (-1652.06674, 6.61959, (1.48749, 70.23)),
        (-22.2619, 1.8, (1.834, 37.16)),
        (-100.37715, 0.27424, None),  # 40
        (35.69607, 4.61833, (1.48749, 70.23)),
        (-67.11834, 4.5, None),
        (0.0, 30.0, (1.60342, 38.01)),
        (0.0, 16.2, (1.51633, 64.15)),
        (0.0, d45, None),  # 45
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
