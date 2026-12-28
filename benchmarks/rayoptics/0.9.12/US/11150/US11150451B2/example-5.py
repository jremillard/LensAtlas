"""US11150451B2/example-5: zoom lens, 14 elements, 51.5 to 242.48 mm, f/4.49 to 6.35. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d24, d26
    1: (51.5, 4.49, 16.1, 1.2, 29.679, 20.216, 5.973, 12.228453),
    2: (146.99, 5.22, 5.5, 32.757, 9.845, 10.855, 23.393, 12.168203),
    3: (242.48, 6.35, 3.4, 39.155, 1.514, 1.386, 50.613, 12.238068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.8675e-06, -2.82414e-09, -5.58002e-12, -5.40323e-14),
}  # fmt: skip


def rows(d5, d12, d20, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.18642, 3.866, (1.62299, 58.1)),  # 1
        (106.62157, 0.15, None),
        (59.10574, 2.0, (1.90275, 36.3)),
        (36.52221, 7.578, (1.49782, 82.6)),
        (-659.38914, d5, None),  # 5
        (29.79653, 1.5, (1.72916, 54.6)),
        (25.16699, 7.18, None),
        (-88.47901, 1.5, (1.816, 46.6)),
        (55.88999, 1.662, None),
        (-43.8691, 1.5, (1.6516, 58.6)),  # 10
        (68.86771, 2.985, (1.80809, 22.7)),
        (-109.96417, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (25.79838, 3.809, (1.59201, 67)),
        (-279.37355, 17.406, None),  # 15
        (-247.49695, 1.5, (2.00069, 25.5)),
        (21.0107, 3.365, (1.49782, 82.6)),
        (-72.37303, 2.817, None),
        (51.6462, 3.167, (1.79504, 28.7)),
        (-54.87648, d20, None),  # 20
        (-383.32468, 3.902, (1.73537, 27.7)),
        (-22.63165, 0.334, None),
        (-22.44228, 1.5, (1.816, 46.6)),
        (52.43184, d24, None),
        (-66.76465, 1.5, (1.5168, 63.9)),  # 25
        (-190.01529, d26, None),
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
