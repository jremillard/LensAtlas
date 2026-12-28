"""US12436372B2/example-1: zoom lens, 24 elements, 103 to 292 mm, f/2.9 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d22, d36, d39, d41
    1: (103.0, 2.9, 11.86, 6.68, 77.53, 2.93, 3.63, 8.11, 32.06),
    2: (166.42, 2.91, 7.41, 43.95, 39.27, 3.93, 7.01, 5.49, 31.28),
    3: (292.0, 2.91, 4.24, 81.22, 1.0, 4.93, 3.6, 9.73, 30.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    43: (0.0, -1.36103e-06, -1.88328e-10, 1.14944e-13, -5.8648e-18),
}  # fmt: skip


def rows(d7, d15, d22, d36, d39, d41):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (435.36, 8.41, (1.48749, 70.2)),  # 1
        (-570.557, 1.0, None),
        (144.875, 11.51, (1.43875, 94.7)),
        (3213.208, 8.5, None),
        (113.847, 13.56, (1.497, 81.5)),  # 5
        (-847.524, 2.7, (1.6134, 44.3)),
        (107.418, d7, None),
        (3163.839, 2.0, (1.5927, 35.3)),
        (57.405, 8.36, None),
        (-101.612, 1.8, (1.497, 81.5)),  # 10
        (161.066, 0.3, None),
        (100.36, 6.63, (1.85478, 24.8)),
        (-264.182, 2.39, None),
        (-115.832, 1.8, (1.6968, 55.5)),
        (491.399, d15, None),  # 15
        (249.103, 5.99, (1.497, 81.5)),
        (-128.65, 0.5, None),
        (129.745, 9.76, (1.497, 81.5)),
        (-74.54, 2.0, (1.673, 38.3)),
        (-1333.86, 0.5, None),  # 20
        (54.405, 7.5, (1.497, 81.5)),
        (433.835, d22, None),
        (0.0, 10.28, None),  # 23: stop
        (-148.769, 1.6, (1.51633, 64.1)),
        (69.371, 9.58, None),  # 25
        (1901.045, 4.1, (1.85478, 24.8)),
        (-96.905, 2.0, None),
        (5198.592, 1.6, (1.90366, 31.3)),
        (59.212, 3.83, None),
        (70.488, 1.8, (1.8081, 22.8)),  # 30
        (44.138, 6.84, (1.59282, 68.6)),
        (-205.857, 0.3, None),
        (71.584, 2.85, (1.804, 46.5)),
        (163.001, 1.5, None),
        (41.273, 2.29, (1.83481, 42.7)),  # 35
        (51.514, d36, None),
        (224.893, 3.05, (1.8081, 22.8)),
        (-149.874, 1.5, (1.7725, 49.6)),
        (46.152, d39, None),
        (52.87, 1.8, (1.497, 81.5)),  # 40
        (37.091, d41, None),
        (90.301, 9.64, (1.58313, 59.4)),
        (-88.102, 9.39, None),
        (-67.82, 1.6, (1.76182, 26.5)),
        (-155.784, 31.93, None),  # 45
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
