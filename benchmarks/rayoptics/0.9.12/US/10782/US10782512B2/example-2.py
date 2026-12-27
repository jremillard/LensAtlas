"""US10782512B2/example-2: zoom lens, 18 elements, 17.92 to 83 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d27, d33
    1: (17.92, 2.44, 40.0, 2.65, 18.429, 1.4, 9.476, 41.536804),
    2: (32.0, 2.44, None, 15.012, 10.126, 5.657, 5.219, 49.712218),
    3: (83.0, 2.44, None, 36.908, 2.4, 9.876, 1.0, 65.540699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.8547e-05, -4.02525e-08, 2.54277e-10, -1.05685e-12, 3.8062e-15),
    23: (0.0, 3.8587e-06, 6.25371e-10, 0.0, 0.0, 0.0),
    33: (-4.9324, 2.65953e-06, 1.69344e-08, -8.71281e-13, 1.49597e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (167.51126, 1.8, (1.84666, 23.8)),  # 1
        (65.36598, 6.8, (1.59319, 67.9)),
        (-2500.0, 0.1, None),
        (53.28844, 4.4, (1.816, 46.6)),
        (148.73119, d5, None),  # 5
        (98.04448, 0.2, (1.56093, 36.6)),
        (60.0, 1.2, (1.804, 46.6)),
        (14.40723, 6.471, None),
        (-27.0, 1.0, (1.816, 46.6)),
        (49.41381, 0.749, None),  # 10
        (42.7651, 4.5, (1.84666, 23.8)),
        (-29.37797, 1.0, None),
        (-19.04811, 1.0, (1.883, 40.7)),
        (-46.90749, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (436.00582, 2.927, (1.54814, 45.8)),
        (-30.11148, 0.15, None),
        (59.43487, 4.0, (1.48749, 70.3)),
        (-28.97361, 1.1, (1.902, 25.3)),
        (-62.61619, 0.1, None),  # 20
        (56.98362, 2.75, (1.49782, 82.6)),
        (-76.57983, d22, None),
        (-41.28693, 0.8, (1.7905, 45)),
        (37.52861, 2.0, (1.902, 25.3)),
        (-3339.5198, 3.0, None),  # 25
        (-26.16246, 1.0, (1.72916, 54.6)),
        (-49.02058, d27, None),
        (36.11715, 4.6, (1.49782, 82.6)),
        (-43.89441, 0.1, None),
        (67.43312, 1.2, (1.91748, 28.6)),  # 30
        (25.37662, 1.31, None),
        (37.12949, 4.271, (1.49786, 82.5)),
        (-39.019, d33, None),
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
