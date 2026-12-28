"""US8724231B2/example-2: zoom lens, 13 elements, 5.18 to 77.84 mm, f/3.07 to 5.72. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d22, d24, d26, d28
    1: (5.18, 3.07, 33.59, 0.5, 9.71, 16.47, 1.79, 7.29, 3.98, 1.855161),
    2: (25.0, 4.33, 7.83, 11.63, 1.54, 6.55, 11.71, 2.43, 8.9, 1.858569),
    3: (77.84, 5.72, 2.53, 17.5, 0.8, 4.3, 13.97, 8.71, 2.51, 1.867768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.279987, -5.35367e-05, -4.45027e-06, 1.59055e-08, 1.04575e-09),
    15: (-0.105117, 6.36084e-06, -8.64819e-07, 2.26861e-08, 0.0),
    16: (-179.154, 1.43988e-04, 0.0, 0.0, 0.0),
    25: (0.0, -2.86643e-04, 5.74087e-07, -2.33846e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.288, 1.1, (1.84666, 23.8)),  # 1
        (20.047, 4.76, (1.497, 81.5)),
        (157.849, 0.1, None),
        (22.449, 3.42, (1.7725, 49.6)),
        (106.336, d5, None),  # 5
        (102.105, 1.05, (1.84954, 40.1)),
        (7.207, 3.24, None),
        (-17.054, 0.6, (1.883, 40.8)),
        (10.643, 0.1, None),
        (10.71, 2.17, (1.94595, 18)),  # 10
        (-238.729, d11, None),
        (-14.788, 0.6, (1.48749, 70.2)),
        (-22.527, 4.5, None),
        (0.0, d14, None),
        (7.5, 3.13, (1.55332, 71.7)),  # 15
        (-67.55, 1.0, None),
        (0.0, 1.0, None),  # 17: stop
        (12.503, 0.6, (1.84666, 23.8)),
        (8.424, 1.27, None),
        (10.57, 4.08, (1.58144, 40.8)),  # 20
        (-4.614, 0.6, (1.8061, 33.3)),
        (69.938, d22, None),
        (-17.595, 0.7, (1.7725, 49.6)),
        (46.227, d24, None),
        (10.257, 3.89, (1.48749, 70.2)),  # 25
        (-13.61, d26, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, d28, None),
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
