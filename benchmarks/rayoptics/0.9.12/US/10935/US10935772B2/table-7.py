"""US10935772B2/table-7: zoom lens, 11 elements, 18.538 to 53.339 mm, f/3.6 to 5.77. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (18.538, 3.605, 38.587, 43.626, 2.45, 6.788, 35.683),
    2: (28.896, 4.55, None, 20.912, 4.207, 8.311, 43.942),
    3: (53.339, 5.767, None, 1.273, 10.084, 7.45, 55.891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.864, 9.368e-06, 2.0539e-09, 4.6218e-11, 7.4937e-15),
    7: (0.0, -1.1011e-05, 5.5255e-08, -2.4435e-09, 0.0),
    8: (0.0, 2.2843e-05, 7.6512e-08, -2.528e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (664.2203, 2.0, (1.59201, 67.02)),  # 1
        (12.4206, 9.063, None),
        (99.0474, 1.7, (1.834, 37.34)),
        (44.9342, 0.382, None),
        (27.4552, 4.648, (1.76182, 26.61)),  # 5
        (82.1402, d6, None),
        (27.5225, 4.248, (1.61881, 63.85)),
        (341.9552, 3.733, None),
        (41.6779, 1.0, (1.84666, 23.78)),
        (17.589, 4.766, (1.5168, 64.2)),  # 10
        (-20.4065, 1.0, None),
        (0.0, d12, None),  # 12: stop
        (-43.889, 2.597, (1.84666, 23.78)),
        (-13.2199, 1.0, (1.8042, 46.5)),
        (29.7835, d15, None),  # 15
        (-217.0738, 2.391, (1.497, 81.61)),
        (-18.3135, 0.3, None),
        (63.0476, 2.475, (1.497, 81.61)),
        (-21.336, 1.0, (1.83481, 42.72)),
        (-161.5834, d20, None),  # 20
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
