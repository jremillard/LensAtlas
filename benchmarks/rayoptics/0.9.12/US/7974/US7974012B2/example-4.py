"""US7974012B2/example-4: zoom lens, 17 elements, 18.4 to 131.2 mm, f/3.7 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d25, d30
    1: (18.4, 3.7, 38.7, 1.749, 18.616, 2.2, 4.813, 39.272704),
    2: (56.3, 5.1, None, 24.474, 6.547, 5.386, 1.627, 60.152725),
    3: (131.2, 5.8, None, 39.858, 0.5, 6.213, 0.8, 77.219202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (23.8303, 9.1184e-06, -6.693e-08, 1.7454e-10, -5.5637e-13),
    21: (-1.4549, 4.7252e-06, -8.6183e-09, 0.0, 0.0),
    27: (-0.6412, -4.6711e-07, -1.2786e-09, -1.1055e-10, -8.7833e-14),
}  # fmt: skip


def rows(d5, d14, d20, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.1569, 1.8, (1.84666, 23.78)),  # 1
        (58.9628, 6.8193, (1.603576, 65.36)),
        (134933.23, 0.1, None),
        (46.6226, 4.415, (1.65616, 58.17)),
        (126.2737, d5, None),  # 5
        (79.1072, 0.2, (1.55389, 38.09)),
        (65.0, 1.25, (1.833557, 41.28)),
        (12.4412, 6.3645, None),
        (-30.7007, 1.0, (1.832041, 37.3)),
        (37.1726, 0.5656, None),  # 10
        (28.6372, 5.0654, (1.851566, 21.89)),
        (-27.5478, 0.8229, None),
        (-19.8405, 1.0028, (1.833884, 42.62)),
        (-83.9641, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (33.4879, 1.75, (1.84666, 23.78)),
        (19.6805, 4.1226, (1.52035, 69.81)),
        (-30.3359, 0.2, None),
        (24.3031, 2.5692, (1.498, 82.5)),
        (-507.4183, d20, None),  # 20
        (-63.2689, 1.06, (1.834032, 42.51)),
        (21.8379, 2.3208, (1.846, 23.8)),
        (90.2702, 4.6, None),
        (-15.3335, 1.0, (1.729157, 54.66)),
        (-27.1645, d25, None),  # 25
        (97.9379, 5.6102, (1.536981, 63.18)),
        (-16.726, 0.2, None),
        (54.2066, 6.4592, (1.513811, 64.41)),
        (-15.961, 1.4, (1.837905, 35.86)),
        (-160.0, d30, None),  # 30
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
