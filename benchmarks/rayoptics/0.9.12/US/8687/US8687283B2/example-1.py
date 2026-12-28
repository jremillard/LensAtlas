"""US8687283B2/example-1: zoom lens, 13 elements, 5.18 to 77.83 mm, f/3.07 to 6.75. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d25, d27
    1: (5.18, 3.07, 33.66, 0.68, 15.51, 0.83, 3.71, 7.92),
    2: (24.84, 5.1, 7.91, 9.55, 3.12, 13.21, 5.64, 6.02),
    3: (77.83, 6.75, 2.54, 15.59, 0.3, 16.02, 10.85, 0.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0621059, 6.07506e-06, -3.4703e-06, 2.38225e-08, 6.5962e-09),
    16: (-0.402932, -9.6964e-05, 1.87467e-07, -9.36504e-09, 0.0),
    17: (4.81084, 1.42165e-04, 0.0, 0.0, 0.0),
    26: (0.0, -1.03025e-04, -3.33041e-07, -1.56813e-08, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d25, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.52, 1.1, (1.84666, 23.8)),  # 1
        (18.752, 4.31, (1.497, 81.5)),
        (204.469, 0.1, None),
        (22.05, 2.72, (1.7725, 49.6)),
        (139.023, d5, None),  # 5
        (-660.316, 1.05, (1.85135, 40.1)),
        (6.025, 3.0, None),
        (-17.819, 0.6, (1.883, 40.8)),
        (17.409, 0.1, None),
        (13.017, 2.04, (1.94595, 18)),  # 10
        (-38.886, 0.8, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, 0.84, None),
        (-18.364, 0.6, (1.883, 40.8)),
        (-60.216, d15, None),  # 15
        (9.059, 2.61, (1.55332, 71.7)),
        (-25.48, 1.0, None),
        (0.0, 1.0, None),  # 18: stop
        (13.906, 0.6, (1.84666, 23.8)),
        (8.221, 1.37, None),  # 20
        (15.337, 3.68, (1.54072, 47.2)),
        (-7.52, 0.6, (1.8061, 33.3)),
        (-14.518, d23, None),
        (-62.97, 0.7, (1.7725, 49.6)),
        (10.426, d25, None),  # 25
        (10.473, 3.64, (1.48749, 70.2)),
        (-16.978, d27, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 3.59, None),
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
