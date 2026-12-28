"""US11099365B2/embodiment-4: zoom lens, 16 elements, 27.81 to 269.6 mm, f/2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d20, d23, d26
    1: (27.81, 2.88, 34.09, 0.44, 90.71, 42.28, 13.9, 2.01, 12.14),
    2: (146.83, 2.88, 8.38, 66.93, 24.21, 5.22, 2.53, 17.31, 45.27),
    3: (269.6, 2.88, 4.59, 89.1, 2.05, 2.63, 18.01, 13.8, 35.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.34238e-07, -1.17394e-10, 3.38299e-13, 0.0),
    7: (1.28491, -1.36453e-06, -8.18123e-10, -7.71969e-13, 3.51337e-16),
    16: (-1.0883, -2.85897e-07, -1.24277e-10, -3.28163e-13, 0.0),
    17: (-1.58356, 1.77885e-06, -9.20963e-10, 1.81893e-13, 0.0),
    23: (11.3006, -2.97738e-08, 2.86159e-10, -2.78264e-13, 0.0),
    26: (0.640134, -1.8284e-06, -6.97982e-10, -3.45367e-12, 0.0),
    27: (-4.69148, 1.0992e-06, 5.59605e-10, 1.0037e-12, -1.83869e-15),
    28: (-8.33348, -2.10074e-06, 2.15863e-09, 5.37001e-13, -1.98537e-15),
}  # fmt: skip


def rows(d5, d12, d13, d20, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (269.568, 3.57, (1.9165, 31.6)),  # 1
        (99.88, 15.04, (1.497, 81.5)),
        (-2358.98, 0.2, None),
        (104.06, 12.34, (1.76385, 48.5)),
        (1018.478, d5, None),  # 5
        (14207.17, 2.26, (1.88202, 37.2)),
        (47.308, 15.47, None),
        (-51.929, 3.51, (1.6968, 55.5)),
        (100.6, 13.37, (1.92286, 18.9)),
        (-69.24, 2.24, None),  # 10
        (-51.395, 3.55, (1.95906, 17.5)),
        (-100.397, d12, None),
        (0.0, d13, None),  # 13: stop
        (55.25, 6.53, (1.59522, 67.7)),
        (227.172, 20.81, None),  # 15
        (52.308, 11.07, (1.497, 81.5)),
        (-89.873, 1.36, None),
        (243.657, 7.15, (1.43875, 94.9)),
        (-54.69, 1.55, (1.64769, 33.8)),
        (73.983, d20, None),  # 20
        (93.595, 2.44, (1.95906, 17.5)),
        (79.805, 5.01, (1.80139, 45.5)),
        (-446.19, d23, None),
        (-1462.939, 3.17, (1.95906, 17.5)),
        (-85.027, 1.36, (1.88202, 37.2)),  # 25
        (38.454, d26, None),
        (115.899, 14.03, (1.55332, 71.7)),
        (-62.909, 24.75, None),
        (0.0, 9.44, (1.51633, 64.1)),
        (0.0, 2.0, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
