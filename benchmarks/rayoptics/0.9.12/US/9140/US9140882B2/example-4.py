"""US9140882B2/example-4: zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d27, d31
    1: (4.04999, 2.91874, None, 0.89998, 35.76116, 6.03285, 4.83196, 0.529848),
    2: (10.79998, 3.71182, 20.77681, 15.68434, 15.85696, 7.04324, 11.32534, 0.529743),
    3: (27.00005, 4.50821, 8.53606, 33.4857, 7.7692, 5.57862, 19.98638, 0.52958),
    4: (68.80017, 5.00673, 3.38074, 49.02588, 3.30159, 5.57862, 24.48645, 0.529403),
    5: (176.29984, 6.10493, 1.29845, 57.66328, 1.85, 31.56489, 3.00019, 0.528784),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.664, 7.9545e-05, -7.84311e-07, 0.0),
    17: (0.0, 9.09695e-05, -2.2174e-06, 0.0),
    21: (-1.2251, -7.86911e-06, 3.34589e-06, -3.52335e-08),
    22: (-1.5292, 2.74626e-05, 5.56682e-06, 0.0),
}  # fmt: skip


def rows(d7, d14, d24, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (285.0493, 1.8, (1.910822, 35.25)),  # 1
        (71.654, 5.4, (1.49782, 82.57)),
        (-297.4587, 0.2, None),
        (71.6702, 3.1, (1.59319, 67.9)),
        (377.891, 0.1, None),  # 5
        (46.5321, 3.4, (1.49782, 82.57)),
        (144.66, d7, None),
        (126.0732, 1.1, (1.883, 40.66)),
        (7.7618, 4.62, None),
        (-26.4844, 0.9, (1.7725, 49.62)),  # 10
        (30.7368, 0.2, None),
        (16.3094, 4.3, (1.80518, 25.45)),
        (-13.4488, 1.0, (1.883, 40.66)),
        (317.7485, d14, None),
        (0.0, 0.75, None),  # 15: stop
        (8.3605, 2.5, (1.592014, 67.02)),
        (-184.1125, 0.2, None),
        (12.3627, 2.3, (1.49782, 82.57)),
        (-68.766, 0.9, (1.834, 37.18)),
        (7.7043, 1.8, None),  # 20
        (14.6432, 1.9, (1.6935, 53.2)),
        (-14.0058, 0.8, None),
        (-16.2578, 0.8, (1.83481, 42.73)),
        (56.4077, d24, None),
        (17.2087, 2.0, (1.48749, 70.32)),  # 25
        (-40.3417, 0.8, (1.801, 34.92)),
        (-194.9438, d27, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.39, None),
        (0.0, 0.5, (1.5168, 63.88)),  # 30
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
