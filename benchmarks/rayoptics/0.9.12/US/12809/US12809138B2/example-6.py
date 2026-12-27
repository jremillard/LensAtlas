"""US12809138B2/example-6: zoom lens, 10 elements, 14.47 to 28.47 mm, f/4.1 to 6.22. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.47, 4.1, 43.35, 15.12, 1.64, 1.83),
    2: (19.96, 5.01, None, 7.96, 0.67, 9.96),
    3: (28.47, 6.22, None, 0.79, 4.33, 13.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.05255e-04, 6.96967e-07, -3.2046e-09),
    4: (0.0, -1.71621e-04, 6.71606e-07, -5.21171e-09),
    16: (0.0, 2.57526e-04, 2.11426e-06, -6.79744e-08),
    17: (0.0, 2.59203e-04, 1.45831e-06, -4.89468e-08),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.086, 1.0, (1.7725, 49.6)),  # 1
        (11.534, 5.04, None),
        (35.096, 2.5, (1.5311, 55.9)),
        (18.745, 1.76, None),
        (34.034, 2.4, (1.84666, 23.8)),  # 5
        (247.52, d6, None),
        (21.135, 3.07, (1.7725, 49.6)),
        (-83.384, 2.42, None),
        (0.0, 1.42, None),  # 9: stop
        (11.906, 1.79, (1.60311, 60.6)),  # 10
        (24.109, 0.36, None),
        (-32.365, 1.05, (1.72151, 29.2)),
        (11.247, 0.46, None),
        (18.005, 2.74, (1.60311, 60.6)),
        (-16.851, d15, None),  # 15
        (-20.785, 2.0, (1.5311, 55.9)),
        (-46.785, d17, None),
        (227.811, 1.0, (1.65844, 50.9)),
        (39.504, 5.98, None),
        (41.856, 6.15, (1.72916, 54.7)),  # 20
        (-63.192, 13.08, None),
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
