"""US10473901B2/example-7: zoom lens, 20 elements, 24.77 to 67.86 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d17, d28, d35, d38
    1: (24.77, 2.9, 42.4, 49.068, 3.346, 19.428, 1.5, 39.982),
    2: (47.5, 2.9, None, 12.647, 19.816, 10.413, 10.465, 39.983),
    3: (67.86, 2.9, None, 1.8, 33.635, 3.291, 17.538, 40.044),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.9547, 5.69885e-06, -1.82979e-09, 8.49633e-13),
    3: (-15.0, -6.77491e-07, -2.49807e-10, 0.0),
    25: (-20.0, 3.06942e-07, -6.70956e-10, 0.0),
    29: (4.8695, -6.89526e-07, 2.25877e-09, 0.0),
}  # fmt: skip


def rows(d7, d17, d28, d35, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (155.89691, 2.9, (1.74389, 49.5)),  # 1
        (29.88191, 12.307, None),
        (-998.95016, 0.38, (1.56093, 36.6)),
        (-380.0, 2.1, (1.755, 52.3)),
        (54.41504, 0.2, None),  # 5
        (48.25639, 5.777, (1.902, 25.3)),
        (111.71017, d7, None),
        (75.52522, 4.5, (1.75, 53)),
        (599.23665, 3.427, None),
        (65.44832, 4.5, (1.755, 52.3)),  # 10
        (-536.13486, 0.864, None),
        (-161.64034, 1.55, (1.902, 25.3)),
        (48.6, 1.455, None),
        (77.92408, 4.65, (1.7725, 49.6)),
        (-199.82321, 7.785, None),  # 15
        (59.54554, 5.676, (1.816, 46.6)),
        (-305.53264, d17, None),
        (0.0, 2.0, None),  # 18: stop
        (-140.0, 1.2, (1.7725, 49.6)),
        (34.07853, 4.022, None),  # 20
        (-34.0, 1.2, (1.72916, 54.6)),
        (-47.36695, 0.1, None),
        (60.05931, 3.182, (1.84666, 23.8)),
        (-160.47286, 0.999, None),
        (-266.9018, 1.1, (1.7725, 49.6)),  # 25
        (80.68524, 0.78, None),
        (68.16544, 1.736, (1.84666, 23.8)),
        (100.0, d28, None),
        (300.52804, 4.082, (1.55332, 71.7)),
        (-61.39111, 0.1, None),  # 30
        (178.1499, 4.513, (1.603, 65.4)),
        (-65.35343, 0.2, None),
        (142.59265, 7.934, (1.6516, 58.6)),
        (-28.88978, 1.4, (1.902, 29.1)),
        (300.0, d35, None),  # 35
        (137.0316, 1.4, (1.83, 37)),
        (64.66324, 3.65, (1.59319, 67.9)),
        (735.0, d38, None),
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
