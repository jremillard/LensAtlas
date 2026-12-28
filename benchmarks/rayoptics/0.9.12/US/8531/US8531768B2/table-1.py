"""US8531768B2/table-1: zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (16.22, 3.6, 47.1, 24.748, 6.268, 7.703, 4.18333),
    2: (28.95, 5.1, 26.7, 10.693, 21.174, 6.114, 4.187381),
    3: (53.51, 5.8, 15.0, 3.022, 47.468, 1.0, 4.196534),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.506e-05, 2.633e-07, -6.673e-10),
    4: (0.0, -8.622e-05, 3.361e-07, -1.316e-09),
    8: (-1.654, 2.252e-05, 7.673e-08, 0.0),
    9: (0.0, 5.473e-05, -5.955e-08, 0.0),
    17: (0.0, 1.953e-05, -5.202e-08, 7.721e-11),
    18: (0.0, 3.153e-05, -1.037e-07, 1.448e-10),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (225.037, 1.2, (1.8042, 46.5)),  # 1
        (15.089, 4.54, None),
        (35.777, 1.4, (1.54358, 55.7)),
        (25.707, 0.1, None),
        (23.83, 2.897, (1.84666, 23.8)),  # 5
        (56.89, d6, None),
        (0.0, 0.2, None),  # 7: stop
        (14.282, 3.4, (1.6935, 53.2)),
        (-36.678, 0.1, None),
        (23.448, 3.4, (1.618, 63.4)),  # 10
        (-23.448, 0.8, (1.6727, 32.2)),
        (10.398, 1.732, None),
        (-65.57, 1.516, (1.72916, 54.7)),
        (-17.504, 0.867, None),
        (-113.94, 0.8, (1.6968, 55.5)),  # 15
        (20.598, d16, None),
        (104.882, 5.377, (1.54358, 55.7)),
        (-38.373, d18, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
