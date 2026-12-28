"""US11022783B2/example-2: zoom lens, 18 elements, 24.72 to 101.84 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d27, d29, d31, d33
    1: (24.72, 4.12, 41.19, 0.75, 21.53, 1.8, 11.59, 0.8, 17.88),
    2: (50.92, 4.12, 23.02, 15.82, 9.07, 3.37, 10.02, 13.48, 19.75),
    3: (101.84, 4.12, 11.99, 34.38, 2.38, 1.4, 11.99, 17.24, 30.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 5.17863e-06, -6.74704e-08, 5.22888e-10, -4.25942e-12, 1.45835e-14),
    9: (0.0, -7.7741e-06, -4.92259e-08, 0.0, 0.0, 0.0),
    26: (0.0, -2.73692e-05, 5.32572e-08, -8.4482e-10, 5.56287e-12, 0.0),
    27: (0.0, 1.47893e-05, 2.32565e-09, -6.75778e-10, 4.79574e-12, 0.0),
    30: (0.0, -8.05959e-05, 1.99191e-07, -1.06561e-09, -7.47195e-13, 8.67762e-15),
    31: (0.0, -7.18829e-05, 2.81391e-07, -1.4432e-09, 4.2065e-12, -5.37088e-15),
}  # fmt: skip


def rows(d5, d13, d27, d29, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (266.275, 1.8, (1.8081, 22.8)),  # 1
        (93.368, 6.52, (1.72916, 54.7)),
        (0.0, 0.15, None),
        (49.826, 6.97, (1.72916, 54.7)),
        (126.155, d5, None),  # 5
        (65.832, 1.25, (1.95375, 32.3)),
        (15.019, 8.19, None),
        (-33.476, 1.1, (1.58313, 59.4)),
        (65.137, 0.15, None),
        (40.325, 5.03, (1.8081, 22.8)),  # 10
        (-40.325, 0.97, None),
        (-25.491, 1.0, (1.804, 46.6)),
        (-63.435, d13, None),
        (0.0, 0.3, None),  # 14: stop
        (44.965, 2.3, (1.91082, 35.3)),  # 15
        (0.0, 0.15, None),
        (21.533, 1.0, (1.95375, 32.3)),
        (13.108, 6.76, (1.59522, 67.7)),
        (-795.231, 1.37, None),
        (-152.936, 0.8, (1.74951, 35.3)),  # 20
        (16.038, 2.88, (2.00069, 25.5)),
        (30.717, 3.81, None),
        (76.401, 0.75, (1.78472, 25.7)),
        (19.11, 3.57, (1.497, 81.5)),
        (0.0, 0.15, None),  # 25
        (24.461, 7.26, (1.58313, 59.4)),
        (-25.212, d27, None),
        (121.315, 0.75, (1.72916, 54.7)),
        (23.846, d29, None),
        (-43.071, 1.5, (1.7645, 49.1)),  # 30
        (-248.821, d31, None),
        (-68.116, 4.5, (1.804, 46.6)),
        (-32.318, d33, None),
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
