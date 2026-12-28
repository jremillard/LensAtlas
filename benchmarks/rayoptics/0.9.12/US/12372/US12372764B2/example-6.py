"""US12372764B2/example-6: zoom lens, 12 elements, 100 to 350 mm, f/5.8 to 8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d15, d18, d20, d22
    1: (100.0, 5.8, 12.21, 14.58, 41.5, 5.0, 10.16, 25.67, 22.61, 29.91),
    2: (181.29, 7.0, 6.81, 53.93, 23.09, 3.36, 8.52, 42.03, 12.33, 45.52),
    3: (350.0, 8.0, 3.54, 97.73, 2.6, 1.53, 1.0, 65.93, 0.9, 62.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -1.82591e-05, -3.28414e-07, 3.26981e-09, -3.45786e-11, 7.88756e-14),
    11: (0.0, -7.18371e-06, -3.69839e-07, 4.13299e-09, -4.1112e-11, 1.06406e-13),
    14: (0.0, 6.94676e-05, -3.36098e-07, 4.13862e-09, -3.50812e-11, 1.18904e-13),
    15: (0.0, 5.41469e-05, -2.50303e-07, 2.53834e-09, -2.06649e-11, 6.7325e-14),
}  # fmt: skip


def rows(d5, d8, d11, d15, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.96, 3.56, (1.48749, 70.2)),  # 1
        (2970.292, 0.15, None),
        (136.612, 1.9, (1.6134, 44.3)),
        (57.926, 5.8, (1.497, 81.5)),
        (1014.952, d5, None),  # 5
        (-98.695, 1.0, (1.804, 46.5)),
        (32.967, 2.85, (2.0509, 26.9)),
        (83.134, d8, None),
        (0.0, 0.6, None),  # 9: stop
        (91.871, 2.4, (1.4971, 81.6)),  # 10
        (-108.954, d11, None),
        (87.448, 3.76, (1.497, 81.5)),
        (-30.162, 2.39, None),
        (-19.786, 2.0, (1.6804, 18.1)),
        (-26.414, d15, None),  # 15
        (12798.799, 2.24, (1.963, 24.1)),
        (-49.891, 0.95, (1.83481, 42.7)),
        (37.33, d18, None),
        (127.306, 5.9, (1.48749, 70.2)),
        (-50.154, d20, None),  # 20
        (-52.612, 1.5, (1.43875, 94.7)),
        (102.645, d22, None),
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
