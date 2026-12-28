"""US8760771B2/example-5: zoom lens, 16 elements, 18.6 to 120 mm, f/3.48 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d18, d27, d29
    1: (18.6, 3.48, 36.29, 0.9, 24.74, 3.31, 7.48, 3.56, 35.608119),
    2: (50.0, 4.9, 15.28, 19.59, 6.8, 4.95, 5.84, 1.79, 57.990137),
    3: (120.0, 5.88, 6.49, 38.16, 1.53, 9.74, 1.05, 1.5, 73.12385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -3.62046e-05, -6.64907e-09, -8.20333e-10, 3.23308e-12, 1.82226e-14),
}  # fmt: skip


def rows(d6, d13, d15, d18, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (95.457, 2.0, (1.84666, 23.8)),
        (58.651, 7.76, (1.497, 81.5)),
        (6401.039, 0.15, None),
        (52.248, 6.39, (1.60311, 60.6)),  # 5
        (239.934, d6, None),
        (165.361, 1.45, (1.91082, 35.3)),
        (15.531, 7.54, None),
        (-49.402, 1.2, (1.7725, 49.6)),
        (66.413, 0.15, None),  # 10
        (30.087, 6.94, (1.84666, 23.8)),
        (-34.011, 1.1, (1.804, 46.6)),
        (87.371, d13, None),
        (100.574, 1.83, (1.8, 29.8)),
        (-68.699, d15, None),  # 15
        (-34.22, 0.7, (1.90366, 31.3)),
        (126.844, 1.5, (1.84666, 23.8)),
        (-120.827, d18, None),
        (22.762, 3.93, (1.51633, 64.1)),
        (-47.446, 0.83, None),  # 20
        (0.0, 3.3, None),  # 21: stop
        (21.131, 5.11, (1.60311, 60.6)),
        (-22.97, 0.75, (1.84666, 23.8)),
        (34.807, 3.44, None),
        (-39.697, 0.7, (1.8, 29.8)),  # 25
        (11.148, 3.12, (1.84666, 23.8)),
        (89.644, d27, None),
        (52.726, 3.53, (1.68893, 31.1)),
        (-45.855, d29, None),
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
