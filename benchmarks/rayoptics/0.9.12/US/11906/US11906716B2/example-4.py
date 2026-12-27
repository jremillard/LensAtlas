"""US11906716B2/example-4: zoom lens, 17 elements, 24.7 to 67.9 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d27, d33
    1: (24.7, 2.92, 42.54, 2.0, 20.342, 10.475, 4.711, 5.973, 11.755537),
    2: (50.0, 2.92, None, 16.966, 6.266, 3.778, 14.758, 2.03, 26.424295),
    3: (67.9, 2.92, None, 30.403, 2.0, 2.048, 17.0, 2.0, 30.20645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.65692e-06, -1.64542e-09, 3.72186e-13, 4.82369e-15),
    15: (0.0, -3.70657e-06, 3.18672e-09, -1.82835e-11, 3.59863e-14),
    27: (0.0, 1.13375e-05, -1.49475e-08, 6.38011e-11, -1.10074e-13),
    30: (0.0, -5.84233e-06, -2.49185e-08, 2.2668e-11, -7.54165e-14),
}  # fmt: skip


def rows(d5, d13, d18, d21, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (500.0, 2.5, (1.84666, 23.8)),  # 1
        (128.5654, 5.629, (1.7725, 49.62)),
        (1528.3565, 0.2, None),
        (51.0685, 4.893, (1.816, 46.59)),
        (84.5957, d5, None),  # 5
        (150.2756, 2.0, (1.74389, 49.53)),
        (19.5218, 9.332, None),
        (-70.599, 1.3, (1.83481, 42.73)),
        (68.8663, 0.377, None),
        (44.7171, 5.665, (1.78472, 25.64)),  # 10
        (-66.3119, 4.463, None),
        (-25.4625, 1.3, (1.603, 65.44)),
        (-54.4747, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (93.5557, 2.758, (1.58913, 61.15)),  # 15
        (731.3943, 0.2, None),
        (45.88, 5.212, (1.59319, 67.9)),
        (-126.9127, d18, None),
        (57.24, 1.3, (1.738, 32.33)),
        (21.3782, 8.742, (1.49782, 82.57)),  # 20
        (-52.7685, d21, None),
        (-23.6692, 1.2, (1.738, 32.33)),
        (-59.4644, 0.2, None),
        (110.3346, 5.8, (1.59349, 67)),
        (-32.1046, 4.444, None),  # 25
        (-114.5585, 3.326, (1.74389, 49.53)),
        (-41.8456, d27, None),
        (-51.0521, 2.929, (1.94594, 17.98)),
        (-33.3238, 0.2, None),
        (-98.8101, 1.5, (1.85108, 40.12)),  # 30
        (58.4711, 6.329, None),
        (-25.4692, 1.4, (1.6968, 55.52)),
        (-42.7921, d33, None),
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
