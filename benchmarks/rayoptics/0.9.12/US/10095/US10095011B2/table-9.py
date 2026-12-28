"""US10095011B2/table-9: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.48, 2.9, 42.7, 2.896, 21.483, 7.37, 37.4991),
    2: (28.36, 2.9, 27.5, 16.148, 8.696, 3.137, 51.221779),
    3: (48.5, 2.9, 16.9, 30.786, 1.1, 1.0, 68.311119),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.828e-05, -3.513e-08, 1.761e-10, -4.909e-13, 8.381e-16),
    18: (0.0, -1.952e-06, 1.246e-10, -1.088e-11, 5.016e-14, 0.0),
    27: (0.0, 2.729e-05, 3.857e-09, 5.713e-11, -1.286e-13, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (469.978, 1.5, (1.84666, 23.8)),  # 1
        (136.287, 4.851, (1.7725, 49.6)),
        (552.997, 0.15, None),
        (58.14, 4.925, (1.7725, 49.6)),
        (142.356, d5, None),  # 5
        (72.163, 0.3, (1.52972, 42.7)),
        (49.575, 1.2, (1.883, 40.8)),
        (15.563, 10.308, None),
        (-38.848, 1.0, (1.883, 40.8)),
        (56.501, 0.443, None),  # 10
        (41.314, 4.976, (1.65412, 39.7)),
        (-30.538, 1.744, None),
        (-19.38, 1.0, (1.72916, 54.7)),
        (107.304, 3.355, (1.84666, 23.8)),
        (-46.273, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (48.315, 5.115, (1.7725, 49.5)),
        (-61.012, 0.2, None),
        (39.222, 3.462, (1.497, 81.6)),
        (207.889, 3.036, None),  # 20
        (-35.637, 1.2, (1.883, 40.8)),
        (125.679, d22, None),
        (35.766, 6.148, (1.497, 81.6)),
        (-44.245, 2.376, None),
        (470.224, 2.5, (1.84666, 23.8)),  # 25
        (60.545, 0.646, (1.52972, 42.7)),
        (418.598, 2.219, None),
        (-61.881, 1.0, (1.90366, 31.3)),
        (93.037, 5.645, (1.497, 81.6)),
        (-36.009, 1.0, None),  # 30
        (-253.333, 4.035, (1.744, 44.8)),
        (-39.917, d32, None),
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
