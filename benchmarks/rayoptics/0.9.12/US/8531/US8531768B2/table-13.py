"""US8531768B2/table-13: zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (16.22, 3.6, 46.7, 23.826, 4.338, 8.823, 4.182354),
    2: (30.0, 5.2, 25.7, 9.882, 21.63, 6.135, 4.186731),
    3: (53.51, 5.8, 15.2, 2.812, 46.579, 1.0, 4.196243),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.166e-05, 4.355e-07, -1.322e-09),
    4: (0.0, -1.025e-04, 4.827e-07, -1.87e-09),
    8: (-2.446, 7.078e-05, -1.802e-07, 0.0),
    9: (0.0, 7.306e-05, -2.24e-07, 0.0),
    17: (0.0, 5.793e-06, -9.687e-10, 1.855e-11),
    18: (0.0, 1.584e-05, -4.002e-08, 7.153e-11),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (441.134, 1.2, (1.8042, 46.5)),  # 1
        (15.334, 4.334, None),
        (36.506, 1.4, (1.54358, 55.7)),
        (26.035, 0.1, None),
        (24.777, 2.877, (1.84666, 23.8)),  # 5
        (66.693, d6, None),
        (0.0, 0.2, None),  # 7: stop
        (13.665, 3.378, (1.6935, 53.2)),
        (-34.783, 0.1, None),
        (24.201, 2.662, (1.618, 63.4)),  # 10
        (-26.411, 0.8, (1.6727, 32.2)),
        (10.345, 2.5, None),
        (-42.413, 1.569, (1.72916, 54.7)),
        (-16.112, 1.266, None),
        (-331.19, 0.8, (1.6968, 55.5)),  # 15
        (19.092, d16, None),
        (184.462, 5.243, (1.54358, 55.7)),
        (-33.706, d18, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
