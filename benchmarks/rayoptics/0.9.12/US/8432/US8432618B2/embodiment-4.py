"""US8432618B2/embodiment-4: zoom lens, 11 elements, 4.75 to 82.712 mm, f/2.93 to 4.68. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.75, 2.92538, 38.8123, 0.6, 28.4388, 5.5127, 5.7566, 0.915401),
    2: (30.0037, 3.79111, None, 21.4842, 4.4953, 6.3659, 13.5544, 0.894113),
    3: (82.7116, 4.68441, None, 29.6706, 2.1, 20.5383, 3.8548, 0.889164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.87746e-05, -3.0682e-07, -5.84784e-09, 4.01084e-11),
    7: (0.0, 5.80741e-05, -2.07929e-06, 2.10065e-07, -4.58775e-09),
    15: (0.0, -5.65776e-04, -1.2432e-05, -8.87354e-07, 4.47878e-09),
    18: (0.0, -1.847e-05, 1.80779e-06, -2.90134e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.61903, 1.15, (1.84666, 23.8)),  # 1
        (33.97817, 5.331, (1.497, 81.6)),
        (-419.228, 0.15, None),
        (29.06281, 3.4, (1.72916, 54.7)),
        (71.02901, d5, None),  # 5
        (196.8307, 1.4, (1.8047, 41)),
        (7.37979, 4.0, None),
        (-32.15681, 0.8, (1.7725, 49.6)),
        (14.08029, 0.8624, None),
        (14.69836, 2.1, (1.92286, 20.9)),  # 10
        (269.3819, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.33147, 2.0, (1.497, 81.6)),
        (108.6357, 2.6, None),
        (13.05271, 1.7, (1.80359, 40.8)),  # 15
        (-10.76513, 0.45, (1.90366, 31.3)),
        (9.64478, d17, None),
        (16.26487, 2.9, (1.60602, 57.4)),
        (-13.78007, 0.55, (1.68893, 31.2)),
        (-52.86986, d20, None),  # 20
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d22, None),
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
