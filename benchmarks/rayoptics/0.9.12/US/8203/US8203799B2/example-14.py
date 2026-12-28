"""US8203799B2/example-14: zoom lens, 14 elements, 5.106 to 24.95 mm, f/3.65 to 4.9. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d24, d26
    1: (5.10614, 3.648, 40.6, 0.46186, 8.89928, 4.72521, 3.70491, 2.19892),
    2: (11.31124, 4.2307, 18.5, 5.35535, 4.00592, 3.36808, 2.8441, 4.41676),
    3: (24.95003, 4.9, 8.9, 9.00888, 0.35227, 1.09372, 0.98495, 8.55038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.7862e-05, 3.8648e-07, 1.3961e-08, -1.4014e-10),
    2: (0.0, -1.2432e-04, 3.3187e-06, -1.4891e-08, 2.5961e-10),
    5: (0.0, -2.9357e-04, -1.0229e-08, -8.8546e-10, -9.3778e-11),
    6: (0.0, -7.0547e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.6118e-06, -2.1018e-07, 6.2962e-09, -8.1553e-11),
    10: (0.0, 3.2985e-03, -8.8576e-05, 1.3222e-06, -9.3772e-09),
    11: (0.0, 2.771e-03, -1.0844e-04, 0.0, 0.0),
    12: (0.0, 2.7007e-03, -6.0056e-05, 0.0, 0.0),
    18: (0.0, -1.5988e-04, 2.2309e-05, 0.0, 0.0),
    19: (0.0, 2.9358e-04, 1.3023e-04, 0.0, 0.0),
    23: (0.0, -1.1892e-03, -5.828e-06, 0.0, 0.0),
    24: (0.0, 4.0721e-04, -1.321e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d17, d24, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-32.6759, 1.0, (2.0017, 20.6)),  # 1
        (24.9684, 1.3, None),
        (0.0, 9.0, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (10.5258, 0.15, (1.63387, 23.38)),  # 5
        (12.8372, 3.6, (1.7432, 49.34)),
        (-20.4256, d7, None),
        (34.0187, 0.5, (2.0033, 28.27)),
        (5.7477, 2.0, None),
        (-7.8588, 0.6, (1.63387, 23.38)),  # 10
        (-6.7151, 0.6, (1.53071, 55.69)),
        (61.1702, 0.15, None),
        (11.0345, 1.4, (1.94595, 17.98)),
        (179.5833, d14, None),
        (9.9349, 1.1, (1.58313, 59.38)),  # 15
        (7415.6576, 0.7, None),
        (0.0, d17, None),  # 17: stop
        (22.2382, 1.0, (1.51633, 64.14)),
        (-19.36, 0.5, None),
        (-6.7898, 0.5, (1.92286, 20.88)),  # 20
        (82.7698, 1.5, (1.58313, 59.38)),
        (-9.7359, 0.15, None),
        (176.4917, 2.2, (1.7432, 49.34)),
        (-5.423, d24, None),
        (311.2715, 0.6, (1.7725, 49.6)),  # 25
        (4.9849, d26, None),
        (-18.0443, 1.7465, (1.58313, 59.38)),
        (-6.7852, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.39995, None),  # 30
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
