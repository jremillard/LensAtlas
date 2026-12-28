"""US9310592B2/embodiment-3: zoom lens, 25 elements, 16 to 89.97 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d18, d24, d26, d29
    1: (16.0, 2.8, 42.77, 0.8, 2.47, 63.7, 11.24),
    2: (50.02, 2.8, 16.48, 51.76, 5.87, 9.31, 11.27),
    3: (89.97, 2.8, 9.34, 68.3, 4.97, 3.49, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (13.258, 3.20378e-07, 2.73143e-10, -2.36261e-13, 8.45351e-17, -1.42141e-20),
    8: (-3.82711, 2.89625e-07, 7.90882e-11, -5.24416e-14, 2.04781e-17, -6.59106e-21),
}  # fmt: skip


def rows(d18, d24, d26, d29):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (216.287, 3.0, (1.7725, 49.6)),  # 1
        (39.958, 28.38, None),
        (-79.457, 2.4, (1.7725, 49.6)),
        (225.141, 2.65, None),
        (161.71, 7.92, (1.95906, 17.5)),  # 5
        (-539.12, 1.05, None),
        (192.358, 11.71, (1.60311, 60.6)),
        (-110.902, 5.81, None),
        (7672.24, 9.44, (1.497, 81.5)),
        (-102.536, 2.4, (1.84666, 23.8)),  # 10
        (-174.749, 0.15, None),
        (171.919, 2.2, (1.84666, 23.8)),
        (60.157, 13.86, (1.43875, 94.9)),
        (494.129, 0.15, None),
        (196.393, 6.2, (1.43387, 95.1)),  # 15
        (-1430.611, 0.15, None),
        (217.892, 10.62, (1.7725, 49.6)),
        (-110.503, d18, None),
        (156.195, 1.0, (2.001, 29.1)),
        (32.989, 7.04, None),  # 20
        (-76.134, 1.0, (1.72916, 54.7)),
        (130.038, 2.33, None),
        (61.404, 7.31, (1.78472, 25.7)),
        (-56.016, d24, None),
        (-43.041, 1.0, (1.83481, 42.7)),  # 25
        (-113.471, d26, None),
        (-46.947, 1.0, (1.72916, 54.7)),
        (142.105, 2.8, (1.92286, 18.9)),
        (-2478.248, d29, None),
        (0.0, 1.46, None),  # 30: stop
        (-1036.033, 4.54, (1.6968, 55.5)),
        (-45.818, 0.15, None),
        (80.552, 7.96, (1.48749, 70.2)),
        (-44.216, 1.0, (2.00069, 25.5)),
        (-162.325, 0.15, None),  # 35
        (29.403, 4.9, (1.58913, 61.1)),
        (89.616, 23.68, None),
        (1339.409, 1.0, (1.883, 40.8)),
        (42.722, 3.25, (1.92286, 18.9)),
        (-81.385, 2.24, None),  # 40
        (-39.062, 1.0, (2.00069, 25.5)),
        (27.764, 1.78, None),
        (36.649, 5.56, (1.48749, 70.2)),
        (-35.62, 0.19, None),
        (37.586, 5.38, (1.48749, 70.2)),  # 45
        (461.019, 46.0, None),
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
