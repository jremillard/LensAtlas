"""US9523843B2/table-12: zoom lens, 19 elements, 18.539 to 291.029 mm, f/3.61 to 5.79. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d28, d33
    1: (18.53928, 3.60631, 39.00856, 2.1, 33.5031, 7.54546, 39.000684),
    2: (105.00169, 5.7613, None, 46.65937, 10.98454, 1.93303, 91.119657),
    3: (291.02949, 5.78825, None, 67.33267, 2.0, 1.5, 105.346624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3.335, 9.4563e-06, -1.5147e-08, -1.1686e-12, 1.6579e-13),
    24: (-1.3009, 6.2381e-06, 8.9682e-09, 0.0, 0.0),
    29: (-21.0, -1.9296e-05, 5.962e-09, -1.656e-10, 4.181e-13),
}  # fmt: skip


def rows(d5, d15, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (127.94447, 2.0, (1.85026, 32.35)),  # 1
        (66.54596, 7.85, (1.49782, 82.52)),
        (-596.23069, 0.1, None),
        (67.44029, 5.4, (1.59319, 67.87)),
        (436.18989, d5, None),  # 5
        (135.29609, 0.15, (1.55389, 38.09)),
        (107.25966, 1.0, (1.804, 46.58)),
        (15.26261, 6.7, None),
        (-34.54986, 1.0, (1.834807, 42.72)),
        (51.89897, 0.1, None),  # 10
        (34.0967, 4.5, (1.784723, 25.68)),
        (-32.12451, 0.9, None),
        (-21.11569, 1.0, (1.882997, 40.76)),
        (-2390.2062, 2.1, (1.92286, 20.5)),
        (-67.61249, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (31.61335, 3.65, (1.59319, 67.87)),
        (-218.55454, 0.1, None),
        (49.13044, 3.2, (1.48749, 70.41)),
        (-63.62105, 0.1, None),  # 20
        (35.35729, 4.25, (1.48749, 70.41)),
        (-34.07826, 1.0, (1.84666, 23.78)),
        (659.96058, 3.9, None),
        (-35.03665, 1.0, (1.756998, 47.82)),
        (17.58221, 3.9, (1.698947, 30.13)),  # 25
        (-95.26227, 3.35, None),
        (-55.52002, 1.0, (1.882997, 40.76)),
        (-585.51718, d28, None),
        (439.79346, 2.2, (1.58913, 61.16)),
        (-53.20688, 0.1, None),  # 30
        (65.13402, 1.0, (1.834, 37.16)),
        (27.72956, 4.1, (1.48749, 70.41)),
        (-58.13289, d33, None),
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
