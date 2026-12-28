"""US8736968B2/example-4: zoom lens, 20 elements, 28.7 to 291.9 mm, f/3.6 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d23, d28, d35
    1: (28.7, 3.6, 38.25, 2.025, 29.61, 2.732, 7.026, 38.462509),
    2: (96.6, 5.5, 12.05, 37.999, 13.247, 7.325, 2.433, 63.68895),
    3: (291.9, 5.9, 4.1, 65.478, 1.208, 8.459, 1.3, 76.649146),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3.881, 1.3626e-06, -3.8149e-09, -1.7705e-11, 1.1444e-13),
    27: (-0.2235, 3.1469e-06, 2.0215e-09, 0.0, 0.0),
    34: (0.0, -2.9251e-06, 3.3679e-08, -1.3515e-11, 7.4135e-15),
}  # fmt: skip


def rows(d5, d14, d23, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.1761, 1.0, (1.8503, 32.35)),  # 1
        (69.4853, 10.0765, (1.4978, 82.52)),
        (-889.6155, 0.1, None),
        (66.6674, 6.5001, (1.603, 65.47)),
        (381.0871, d5, None),  # 5
        (79.9451, 0.1006, (1.5539, 38.09)),
        (74.7011, 1.0028, (1.804, 46.58)),
        (17.852, 7.3031, None),
        (-48.6373, 1.0, (1.816, 46.63)),
        (58.7199, 0.1492, None),  # 10
        (33.708, 4.599, (1.8467, 23.77)),
        (-45.7479, 1.1779, None),
        (-26.865, 1.0, (1.816, 46.63)),
        (-8904.0687, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (30.7323, 3.5, (1.603, 65.47)),
        (-107.2786, 0.1, None),
        (48.7571, 1.0, (1.8348, 42.72)),
        (15.4106, 5.5, (1.603, 65.47)),
        (-217.8297, 0.3, None),  # 20
        (49.0547, 3.5679, (1.603, 65.47)),
        (-29.6706, 1.4591, (1.8503, 32.35)),
        (-160.3002, d23, None),
        (-142.1433, 1.0, (1.7725, 49.61)),
        (16.317, 2.9126, (1.8503, 32.35)),  # 25
        (48.2164, 6.0283, None),
        (-14.4254, 1.0, (1.804, 46.58)),
        (-17.268, d28, None),
        (-1093.1368, 4.7467, (1.5186, 69.89)),
        (-22.8468, 0.1, None),  # 30
        (42.0285, 6.9126, (1.5174, 52.32)),
        (-19.2157, 1.0, (1.8348, 42.72)),
        (-34.6022, 1.5145, None),
        (-23.6619, 1.0, (1.816, 46.62)),
        (-311.6038, d35, None),  # 35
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
