"""US10095010B2/embodiment-6: zoom lens, 18 elements, 8.4 to 126 mm, f/2.8 to 4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15, d18, d25, d28
    1: (8.4, 2.8, 37.5, 0.61, 1.54, 39.32, 12.91, 1.9, 12.7),
    2: (45.6, 3.64, 9.23, 26.92, 1.03, 13.52, 0.93, 10.26, 16.33),
    3: (126.0, 4.0, 3.37, 38.2, 2.18, 1.1, 0.43, 12.48, 14.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (588791.0, 1.02511e-04, -1.45501e-06, 7.96028e-09),
    11: (11.7893, 6.36708e-05, -1.67337e-06, 8.7788e-09),
    19: (-1.50523, 3.08137e-05, 2.01178e-08, 1.64397e-10),
    20: (-241.758, 1.01897e-05, 3.99992e-08, -1.48204e-10),
}  # fmt: skip


def rows(d7, d13, d15, d18, d25, d28):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.928, 1.62, (2.0033, 28.3)),  # 1
        (51.708, 9.43, (1.497, 81.5)),
        (-1538.589, 0.17, None),
        (56.271, 4.84, (1.497, 81.5)),
        (204.533, 0.17, None),  # 5
        (55.495, 3.81, (1.76385, 48.5)),
        (229.615, d7, None),
        (1072.212, 0.8, (1.883, 40.8)),
        (12.839, 3.49, None),
        (8802.672, 1.2, (1.59522, 67.7)),  # 10
        (39.328, 3.17, None),
        (-16.089, 0.6, (1.59522, 67.7)),
        (-298.012, d13, None),
        (125.068, 1.59, (1.92286, 18.9)),
        (-68.622, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (200.0, 2.0, (1.7725, 49.6)),
        (-200.0, d18, None),
        (17.029, 4.72, (1.58313, 59.4)),
        (-132.441, 4.23, None),  # 20
        (124.99, 0.63, (1.834, 37.2)),
        (12.756, 5.55, (1.437, 95.1)),
        (-31.824, 0.57, None),
        (29.028, 2.0, (1.618, 63.3)),
        (-285.945, d25, None),  # 25
        (-1421.717, 1.82, (1.84666, 23.9)),
        (-31.217, 0.82, (1.7859, 44.2)),
        (16.605, d28, None),
        (98.806, 0.7, (2.00069, 25.5)),
        (22.514, 3.51, (1.48749, 70.2)),  # 30
        (-69.07, 0.17, None),
        (20.267, 4.48, (1.48749, 70.2)),
        (-43.325, 3.96, None),
        (0.0, 1.8, (1.51633, 64.1)),
        (0.0, 7.17, None),  # 35
        (0.0, 0.06, None),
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
