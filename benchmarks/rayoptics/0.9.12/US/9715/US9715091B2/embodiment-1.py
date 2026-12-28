"""US9715091B2/embodiment-1: zoom lens, 26 elements, 8.9 to 1023.5 mm, f/1.8 to 5.3. RayOptics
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
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d27, d50
    1: (8.9, 1.8, 31.72, 2.82, 277.24, 0.78, 3.0, 11.957649),
    2: (90.0, 1.8, 3.5, 157.56, 97.34, 10.55, 18.39, 11.96029),
    3: (1023.5, 5.3, 0.31, 206.43, 2.0, 59.46, 15.96, 12.030881),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-4155620.0, 6.03842e-07, -2.92255e-10, 1.02124e-13),
    19: (-73.3314, 4.79311e-07, 3.65689e-11, -1.99253e-15),
    25: (1.92273, -7.93312e-08, -2.43104e-11, 7.41843e-15),
}  # fmt: skip


def rows(d10, d17, d24, d27, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (3985.747, 6.0, (1.834, 37.2)),  # 1
        (345.219, 2.24, None),
        (350.731, 25.92, (1.43387, 95.1)),
        (-634.409, 27.72, None),
        (329.46, 19.51, (1.43387, 95.1)),  # 5
        (-4308.249, 0.25, None),
        (260.932, 19.16, (1.43387, 95.1)),
        (1950.635, 1.2, None),
        (213.609, 14.0, (1.497, 81.5)),
        (393.837, d10, None),  # 10
        (20598.048, 2.2, (2.0033, 28.3)),
        (44.632, 8.84, None),
        (-66.973, 1.4, (1.883, 40.8)),
        (52.127, 8.74, (1.95906, 17.5)),
        (-73.546, 1.53, None),  # 15
        (-54.749, 1.6, (1.90366, 31.3)),
        (-582.266, d17, None),
        (128.983, 9.05, (1.59282, 68.6)),
        (-440.727, 0.5, None),
        (123.132, 14.63, (1.59282, 68.6)),  # 20
        (-154.849, 0.2, None),
        (133.822, 2.5, (1.80518, 25.4)),
        (56.533, 17.88, (1.43875, 94.9)),
        (-212.021, d24, None),
        (198.349, 3.5, (1.6668, 33)),  # 25
        (103.927, 7.48, (1.64, 60.1)),
        (-8144.734, d27, None),
        (0.0, 2.88, None),  # 28: stop
        (-98.274, 1.4, (1.816, 46.6)),
        (23.407, 0.2, None),  # 30
        (23.936, 5.69, (1.80809, 22.8)),
        (390.28, 5.26, None),
        (-63.075, 1.4, (1.883, 40.8)),
        (89.459, 19.95, None),
        (-196.119, 1.8, (1.64, 60.1)),  # 35
        (94.86, 3.94, (1.84666, 23.8)),
        (126.948, 3.03, None),
        (1201.962, 7.0, (1.48749, 70.2)),
        (-34.275, 0.2, None),
        (-622.792, 1.6, (1.883, 40.8)),  # 40
        (37.272, 9.92, (1.497, 81.5)),
        (-49.934, 0.2, None),
        (160.862, 8.66, (1.54814, 45.8)),
        (-34.283, 1.6, (1.883, 40.8)),
        (-144.347, 0.2, None),  # 45
        (95.118, 10.08, (1.48749, 70.2)),
        (-41.802, 14.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, d50, None),  # 50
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
