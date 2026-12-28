"""US8018659B2/example-23: zoom lens, 14 elements, 6.051 to 29.959 mm, f/3.81 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d14, d15, d21, d23
    1: (6.05085, 3.8054, 36.7, 0.59913, 8.95504, 6.66833, 3.9024, 5.20992),
    2: (13.53484, 4.0571, 15.5, 5.71699, 3.84264, 5.97666, 3.58864, 6.214),
    3: (29.95876, 5.9, 7.2, 8.15818, 1.39602, 1.19734, 12.58401, 1.99936),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.0313, 1.2722e-05, -1.0302e-06, -2.5692e-08),
    8: (-0.1603, 5.696e-05, -3.1938e-06, 5.5804e-08),
    9: (0.1383, 4.202e-05, -2.4211e-06, 5.728e-09),
    11: (-0.8907, -4.3081e-05, 2.0637e-05, -4.6555e-07),
    16: (-0.6054, 4.4377e-04, 6.5556e-06, 2.898e-06),
    17: (-0.9025, 8.4799e-04, -8.1763e-06, 5.9727e-06),
    22: (-0.6752, 2.9479e-05, 3.8672e-06, -4.5181e-08),
}  # fmt: skip


def rows(d9, d14, d15, d21, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.1701, 1.0, (2.00069, 25.46)),  # 1
        (12.7259, 2.2, None),
        (0.0, 9.5, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (33.2166, 2.1, (1.7432, 49.34)),  # 5
        (-26.5534, 0.15, None),
        (27.0559, 0.1, (1.66, 20)),
        (14.6905, 2.0, (1.8061, 40.92)),
        (-50.6585, d9, None),
        (-601.9754, 0.5, (1.83481, 42.71)),  # 10
        (12.307, 1.2, None),
        (-13.765, 0.5, (1.83481, 42.71)),
        (8.0593, 1.3, (1.94595, 17.98)),
        (34.8494, d14, None),
        (0.0, d15, None),  # 15: stop
        (7.2533, 2.3, (1.8061, 40.92)),
        (-40.8368, 0.15, None),
        (8.7261, 2.4, (1.6968, 55.53)),
        (-8.3759, 0.2, (1.66, 20)),
        (-18.4148, 0.5, (2.095, 29.4)),  # 20
        (5.1627, d21, None),
        (8.8983, 1.6, (1.5254, 56.25)),
        (25.918, d23, None),
        (12.9331, 0.6, (2.095, 29.4)),
        (7.2378, 2.3, (1.51742, 52.43)),  # 25
        (-83.6666, 1.0, None),
        (0.0, 0.8675, (1.51633, 64.14)),
        (0.0, 0.9998, None),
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
