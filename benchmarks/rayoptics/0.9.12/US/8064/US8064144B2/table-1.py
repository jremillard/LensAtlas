"""US8064144B2/table-1: zoom lens, 12 elements, 4.752 to 82.529 mm, f/2.92 to 4.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7524, 2.91648, 38.5456, 0.6, 30.3658, 6.426, 5.5741, 0.876408),
    2: (33.0049, 3.48271, None, 26.5565, 3.5702, 6.1225, 11.9973, 0.87177),
    3: (82.529, 4.34807, None, 33.9577, 2.1, 18.5502, 3.4581, 0.878598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.50052e-04, -1.20811e-05, 1.44741e-07, -1.04598e-09),
    9: (0.0, 2.88194e-04, -1.2052e-05, 1.42732e-07, -6.36269e-10),
    16: (0.0, -3.76392e-04, -5.68479e-06, -4.59085e-07, 4.3796e-09),
    19: (0.0, -5.44658e-05, 2.1243e-06, -3.5519e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.67874, 1.15, (2.2, 24)),  # 1
        (36.43543, 5.0534, (1.497, 81.6)),
        (-416.24419, 0.15, None),
        (31.15733, 3.5766, (1.75161, 48.6)),
        (85.40205, d5, None),  # 5
        (41.03425, 0.7, (2, 40)),
        (7.60737, 4.2999, None),
        (-19.89329, 0.8, (1.725, 54)),
        (32.70363, 0.9964, None),
        (22.93899, 1.674, (2.2, 24)),  # 10
        (-97.37342, 0.45, (1.79999, 41.7)),
        (111.71189, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (7.49994, 1.9275, (1.63645, 59.1)),
        (215.91767, 1.6979, None),  # 15
        (9.4319, 1.9084, (1.69652, 42)),
        (-11.33555, 0.45, (1.80595, 30)),
        (5.99424, d18, None),
        (12.22671, 2.8, (1.50044, 69)),
        (-14.83348, 0.45, (1.847, 23.8)),  # 20
        (-22.64524, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
