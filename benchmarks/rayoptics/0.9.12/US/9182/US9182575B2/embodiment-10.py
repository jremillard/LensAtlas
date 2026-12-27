"""US9182575B2/embodiment-10: zoom lens, 8 elements, 4.659 to 22.119 mm, f/2.91 to 6.13. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (4.6588, 2.90561, 41.009, 14.7264, 4.9288, 2.2595, 0.725801),
    2: (10.15, 4.46552, None, 4.2856, 9.6091, 3.6533, 0.732536),
    3: (22.1189, 6.13304, None, 0.3, 24.0017, 2.9833, 0.655381),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.96052e-05, -5.44364e-06, 1.84959e-07, -1.85294e-09, 0.0, 0.0, 0.0),
    2: (-0.701947, -6.24141e-06, -1.63099e-05, 1.31846e-06, -1.11371e-07, 5.01378e-09, -9.87969e-11, 5.64359e-13),
    5: (0.0, -2.75821e-04, -3.29535e-05, 8.16234e-06, -1.41592e-06, 1.1237e-07, -3.21408e-09, 0.0),
    14: (0.0, -1.38176e-05, -6.21437e-05, 9.32874e-06, -5.46078e-07, 9.60122e-09, 0.0, 0.0),
    15: (0.0, 2.21664e-04, -1.07372e-04, 1.35168e-05, -7.2881e-07, 1.26395e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.766, 0.3, (1.8047, 41)),  # 1
        (4.626, 1.943, None),
        (8.929, 1.504, (2.0196, 21.5)),
        (16.941, d4, None),
        (5.7, 1.196, (1.80359, 40.8)),  # 5
        (27.403, 0.15, None),
        (5.358, 1.533, (1.497, 81.6)),
        (23.321, 0.01, (1.56732, 42.8)),
        (23.321, 0.3, (1.84666, 23.8)),
        (3.774, 0.635, None),  # 10
        (23.146, 0.7, (1.83481, 42.7)),
        (-23.146, 0.448, None),
        (0.0, d13, None),  # 13: stop
        (16.735, 1.362, (1.51845, 70)),
        (-35.046, d15, None),  # 15
        (0.0, 0.78, (1.5168, 64.2)),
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
