"""US8223224B2/embodiment-2: zoom lens, 27 elements, 3.85 to 53.9 mm, f/1.89 to 2.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 32  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d19, d28, d31, d52
    1: (3.85, 1.89, 55.01, 0.46, 43.0, 11.7, 6.63725),
    2: (14.4, 1.89, 20.91, 30.12, 10.62, 14.42, 6.64202),
    3: (53.9, 2.77, 5.83, 42.82, 8.52, 3.83, 6.603715),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (5.31002, -2.9341e-05, 3.43635e-06, -3.55248e-08, -2.83495e-10, 1.32522e-11, -3.90687e-13, 5.61324e-15, -9.82135e-18, 0.0, 0.0),
    10: (3.49649, -5.5936e-06, 9.99447e-07, 2.47649e-08, -6.51519e-10, -8.00307e-12, 1.82958e-13, -5.68842e-14, 2.76247e-15, -2.36423e-17, -3.2007e-19),
    12: (-3.77482, 1.41681e-06, 1.13718e-06, -2.34451e-10, -1.26652e-10, 2.21313e-11, 1.0917e-12, -1.02645e-14, -7.16665e-16, -1.25994e-17, 5.52685e-19),
}  # fmt: skip


def rows(d19, d28, d31, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (148.91537, 2.25, (1.882997, 40.76)),  # 1
        (32.00033, 17.20243, None),
        (85.79575, 1.8, (1.7725, 49.5)),
        (47.502, 15.4971, None),
        (-81.25871, 1.7, (1.7725, 49.5)),  # 5
        (159.91592, 0.135, None),
        (82.55361, 5.74046, (1.80515, 25.5)),
        (337.40325, 2.50702, None),
        (461.78735, 5.83074, (1.603112, 60.64)),
        (-126.39592, 4.71717, None),  # 10
        (184.51952, 7.47208, (1.43875, 94.99)),
        (-92.29319, 0.135, None),
        (113.8316, 1.7, (1.88221, 23.78)),
        (57.73227, 14.4554, (1.43875, 94.99)),
        (-142.42453, 0.162, None),  # 15
        (199.25496, 12.93464, (1.496999, 81.54)),
        (-62.85393, 0.162, None),
        (96.17157, 6.29833, (1.5924, 68.3)),
        (-2569.66378, d19, None),
        (58.65986, 0.9, (1.882997, 40.76)),  # 20
        (17.29298, 3.71131, None),
        (-126.78459, 0.9, (1.834, 37.16)),
        (30.79447, 2.62551, None),
        (-173.36127, 6.03826, (1.784723, 25.68)),
        (-11.66587, 0.9, (1.882997, 40.76)),  # 25
        (-151.85845, 0.12819, None),
        (35.71912, 2.17651, (1.592701, 35.31)),
        (207.02341, d28, None),
        (-26.27977, 0.8, (1.740999, 52.64)),
        (44.22241, 2.19602, (1.808095, 22.76)),  # 30
        (-510.04731, d31, None),
        (0.0, 1.4, None),  # 32: stop
        (4615.65877, 2.98519, (1.72342, 37.95)),
        (-58.53296, 0.15, None),
        (63.01824, 4.46957, (1.639999, 60.07)),  # 35
        (-78.96423, 0.22, None),
        (56.57823, 6.76527, (1.51633, 64.14)),
        (-39.18587, 1.0, (1.882997, 40.76)),
        (112.03673, 34.0, None),
        (68.23275, 5.15077, (1.567322, 42.8)),  # 40
        (-53.02455, 0.3, None),
        (521.27243, 1.0, (1.882997, 40.76)),
        (17.37609, 6.40031, (1.51633, 64.14)),
        (-383.7155, 0.2, None),
        (32.63023, 7.45733, (1.51633, 64.14)),  # 45
        (-25.09727, 1.0, (1.882997, 40.76)),
        (88.93537, 0.87964, None),
        (39.08867, 6.24935, (1.48749, 70.23)),
        (-29.08824, 4.0, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 50
        (0.0, 13.2, (1.5168, 64.17)),
        (0.0, d52, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
