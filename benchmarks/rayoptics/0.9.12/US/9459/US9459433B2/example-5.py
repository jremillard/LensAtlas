"""US9459433B2/example-5: zoom lens, 16 elements, 40.8 to 147 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22, d24
    1: (40.8, 2.88, 15.44, 2.4943, 52.44395, 2.50417, 17.07154, 2.73663),
    2: (77.27, 2.88, None, 30.59582, 25.5283, 4.76227, 13.51727, 2.84689),
    3: (147.0, 2.88, None, 51.19639, 2.0, 4.18222, 17.35716, 2.51489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.4143e-06, 7.9218e-09, 3.1335e-11, 1.1407e-13),
    14: (0.0, 1.2359e-05, 9.5589e-09, 2.5501e-11, 1.6154e-13),
    22: (-0.1354, -8.5033e-07, 1.0132e-09, 6.926e-12, -3.4094e-13),
    25: (-0.738, 2.2116e-06, -2.0812e-09, 4.2918e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.9486, 2.6, (1.7847, 26.29)),  # 1
        (85.7108, 7.71, (1.497, 81.61)),
        (-378.5479, 0.15, None),
        (97.2254, 5.57, (1.43875, 94.93)),
        (1550.7095, d5, None),  # 5
        (-193.9455, 3.34, (1.8081, 22.76)),
        (-56.1806, 1.6, (1.48749, 70.23)),
        (30.9727, 2.72, (1.8, 29.84)),
        (39.6063, 4.62, None),
        (-49.0198, 1.5, (1.83481, 42.73)),  # 10
        (412.1838, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (36.8396, 5.93, (1.497, 81.61)),
        (-99.6733, 7.26, None),
        (71.6875, 1.5, (1.84666, 23.78)),  # 15
        (32.9642, 6.89, (1.59282, 68.63)),
        (-48.6098, 0.15, None),
        (160.2791, 3.34, (1.497, 81.61)),
        (-108.2042, d19, None),
        (612.6728, 2.0, (1.92286, 18.9)),  # 20
        (-91.2779, 1.0, (1.7432, 49.29)),
        (22.2784, d22, None),
        (-767.1005, 1.0, (1.62004, 36.26)),
        (27.5755, d24, None),
        (31.2366, 7.69, (1.8061, 40.88)),  # 25
        (-26.4752, 1.3, (1.64769, 33.79)),
        (0.0, 26.8405, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
