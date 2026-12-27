"""US8325425B2/table-52: zoom lens, 8 elements, 6.799 to 44.457 mm, f/3.53 to 6.03. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7994, 3.53136, 32.0505, 0.5, 17.4263, 3.9465, 6.4503, 0.499356),
    2: (17.3321, 4.13883, None, 10.2297, 5.366, 4.4359, 9.24, 0.53412),
    3: (44.4573, 6.02867, None, 18.3237, 1.45, 18.988, 2.5357, 0.503814),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.17769e-05, 2.52415e-07, 0.0, 0.0),
    5: (-2.05246, 1.03297e-03, -6.21595e-06, 1.71504e-07, 9.00685e-10),
    9: (-0.368884, 4.03259e-05, 1.87605e-05, -4.20225e-06, 3.87468e-07),
    14: (0.0, 5.68131e-05, 5.49828e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.21902, 0.8, (1.92286, 20.9)),  # 1
        (17.02733, 3.0, (1.7725, 49.6)),
        (141.436, d3, None),
        (-74.12426, 1.0, (1.85976, 40.6)),
        (5.93476, 1.3922, None),  # 5
        (8.14754, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.6015, 2.5, (1.77377, 47.2)),
        (13.28805, 0.4, (1.84666, 23.8)),  # 10
        (4.00087, 0.5, None),
        (11.41115, 1.5, (1.8042, 46.5)),
        (-89.00278, d13, None),
        (14.81798, 1.8, (1.58913, 61.3)),
        (-135.3392, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
