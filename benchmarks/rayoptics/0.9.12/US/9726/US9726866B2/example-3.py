"""US9726866B2/example-3: zoom lens, 13 elements, 3.94 to 87.68 mm, f/1.85 to 2.88. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25, d27
    1: (3.94, 1.85, 34.97, 0.66, 34.24, 4.56, 10.48, 6.64, 0.997062),
    2: (38.76, 2.68, 4.06, 28.95, 5.95, 3.17, 4.62, 13.9, 0.998387),
    3: (87.68, 2.88, 1.8, 33.27, 1.64, 3.11, 10.25, 8.33, 0.97203),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.450803, -1.33946e-05, -2.84777e-07),
    21: (-1.31826, 2.06647e-05, 1.32008e-06),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.533, 1.63, (1.8061, 33.3)),  # 1
        (35.312, 6.55, (1.437, 95.1)),
        (-731.128, 0.16, None),
        (66.197, 2.31, (1.497, 81.5)),
        (239.131, 0.17, None),  # 5
        (31.288, 4.12, (1.59522, 67.7)),
        (188.277, d7, None),
        (117.072, 0.62, (1.883, 40.8)),
        (7.241, 3.2, None),
        (-348.351, 0.6, (2.00069, 25.5)),  # 10
        (78.155, 1.12, None),
        (-18.328, 0.6, (1.91082, 35.3)),
        (35.258, 0.17, None),
        (22.32, 1.92, (2.10205, 16.8)),
        (-63.226, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (9.731, 3.37, (1.58313, 59.4)),
        (-72.681, 2.96, None),
        (526.078, 0.6, (1.8061, 33.3)),
        (8.789, 0.85, None),  # 20
        (11.845, 2.14, (1.55332, 71.7)),
        (-62.598, d22, None),
        (15.631, 3.15, (1.59522, 67.7)),
        (-12.878, 0.6, (1.90366, 31.3)),
        (-27.059, d25, None),  # 25
        (0.0, 1.97, (1.51633, 64.1)),
        (0.0, d27, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
