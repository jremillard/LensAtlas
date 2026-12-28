"""US11662560B2/example-5: zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.56 to 6.5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d11, d15
    1: (18.53, 4.56, 33.79, 31.48, 1.56, 29.46),
    2: (27.0, 5.23, 26.84, 15.36, 1.59, 36.42),
    3: (43.65, 6.5, 17.38, 1.5, 1.93, 48.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.24978e-04, 2.71294e-07, 1.41979e-09, -9.72356e-12),
    4: (0.0, -1.37193e-04, 3.71703e-07, 7.25801e-10, -7.69387e-12),
    14: (0.0, 4.49135e-05, 1.5468e-06, -2.3502e-08, 2.91319e-10),
    15: (0.0, 7.57248e-05, 1.14052e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.059, 1.0, (1.63854, 55.4)),  # 1
        (14.114, 7.33, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (51.376, 0.4, None),
        (49.503, 1.99, (1.84666, 23.8)),  # 5
        (177.062, d6, None),
        (127.256, 1.73, (1.6779, 55.3)),
        (-47.359, 1.0, None),
        (0.0, 1.5, None),  # 9: stop
        (17.235, 2.61, (1.804, 46.6)),  # 10
        (358.823, d11, None),
        (-117.524, 0.7, (1.84666, 23.8)),
        (21.736, 7.12, None),
        (-221.529, 2.41, (1.5311, 55.9)),
        (-28.819, d15, None),  # 15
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
