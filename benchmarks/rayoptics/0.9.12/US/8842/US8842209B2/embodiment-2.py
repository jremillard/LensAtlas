"""US8842209B2/embodiment-2: zoom lens, 17 elements, 12.421 to 115.78 mm, f/4.15 to 5.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d14, d22, d25, d28
    1: (12.421, 4.15035, 41.815, 0.7, 35.3191, 16.6505, 1.9662, 4.3904, 14.619618),
    2: (37.9215, 5.26013, None, 17.4255, 18.5935, 2.516, 3.359, 17.1322, 14.603169),
    3: (115.7797, 5.80106, None, 35.0191, 1.0, 0.7, 7.5259, 14.7812, 14.562922),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 1.30616e-06, -1.14924e-10, -8.86775e-13, 1.24163e-15, -6.54677e-19, 1.61156e-21),
    5: (0.0, 2.51187e-05, -1.25139e-07, 5.64373e-10, -1.37447e-12, 8.94268e-16, 0.0),
    15: (0.0, -3.36509e-05, -9.57334e-08, -9.08472e-10, -8.52124e-12, 0.0, 0.0),
    16: (0.0, 7.7999e-07, 2.56834e-09, 6.20367e-11, -7.08705e-12, 0.0, 0.0),
    20: (0.0, -3.85145e-05, -1.35207e-07, 3.75862e-09, -2.89813e-11, -6.73117e-19, 0.0),
    25: (0.0, 1.28948e-05, -1.65633e-07, -5.74343e-09, 6.49197e-11, 0.0, 0.0),
    26: (0.0, 2.3687e-05, 8.94156e-08, -4.73295e-10, 1.33864e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d14, d22, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.9179, 1.5, (1.84666, 23.8)),  # 1
        (30.906, 7.6679, (1.59282, 68.6)),
        (-488.4854, 0.1, (1.51358, 51.6)),
        (-486.0056, d4, None),
        (-151.6281, 0.1, (1.51358, 51.6)),  # 5
        (-677.7242, 1.0, (1.91082, 35.2)),
        (13.8627, 6.4473, None),
        (-32.8299, 0.6, (1.883, 40.8)),
        (91.0654, 0.2, None),
        (40.2677, 2.979, (1.95906, 17.5)),  # 10
        (-93.58, d11, None),
        (0.0, 1.0, None),  # 12: stop
        (63.4018, 1.1148, (1.48749, 70.4)),
        (-936.8153, d14, None),
        (12.7798, 3.6701, (1.51845, 70)),  # 15
        (-98.5508, 0.2, None),
        (15.679, 3.0694, (1.6131, 44.4)),
        (-74.0031, 0.55, (1.91082, 35.2)),
        (10.9756, 1.4386, None),
        (19.4211, 3.9996, (1.58913, 61.3)),  # 20
        (-14.2294, 0.5, (1.84666, 23.8)),
        (-22.4822, d22, None),
        (105.0267, 2.532, (1.92286, 20.9)),
        (-15.6057, 0.8, (1.88202, 37.2)),
        (12.6904, d25, None),  # 25
        (51.8766, 4.7846, (1.51845, 70)),
        (-23.8911, 0.7, (2.00069, 25.5)),
        (-40.5365, d28, None),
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
