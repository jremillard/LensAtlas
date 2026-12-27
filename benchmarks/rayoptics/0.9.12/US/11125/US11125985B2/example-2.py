"""US11125985B2/example-2: zoom lens, 28 elements, 29.096 to 100.381 mm, f/2.75 to 2.76. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d34
    1: (29.096, 2.75, 39.6, 1.344, 1.6, 44.784, 21.048),
    2: (100.381, 2.76, None, 64.268, 1.587, 1.376, 1.545),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 3.593365e-07, -4.8148986e-11, 4.757192e-14, -8.4335808e-17, 9.4923671e-20, -6.1620585e-23, 2.2789967e-26, -4.5097713e-30, 3.7311725e-34),
    16: (0.0, -7.6563146e-07, 1.7616641e-10, -1.7503423e-12, 4.1820116e-15, -6.4623949e-18, 6.2313186e-21, -3.6729283e-24, 1.2086819e-27, -1.7013191e-31),
    18: (0.0, 3.0181759e-07, -7.7257062e-10, 6.1416226e-12, -1.7897192e-14, 2.1885381e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d25, d28, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (171.58622, 2.9, (1.7725, 49.6)),  # 1
        (48.60432, 26.868, None),
        (-92.24749, 2.399, (1.55032, 75.5)),
        (794.16247, 0.539, None),
        (88.58331, 4.9, (1.53996, 59.46)),  # 5
        (142.91667, 2.952, None),
        (140.06699, 13.625, (1.437, 95.1)),
        (-129.48065, 0.125, None),
        (155.09605, 2.399, (1.84666, 23.78)),
        (99.1186, 13.898, None),  # 10
        (62.26591, 13.052, (1.437, 95.1)),
        (943.90705, 0.501, None),
        (421.23695, 2.42, (1.51823, 58.9)),
        (114.42899, 10.473, (1.437, 95.1)),
        (-202.76376, 0.121, None),  # 15
        (80.53034, 5.29, (1.57099, 50.8)),
        (291.98535, d17, None),
        (111.49447, 1.0, (1.90366, 31.31)),
        (29.39525, 6.687, None),
        (-97.12212, 1.01, (1.497, 81.54)),  # 20
        (33.12921, 5.643, (2.00069, 25.46)),
        (2505.01645, 3.554, None),
        (-44.46811, 1.05, (1.7552, 27.51)),
        (-44.87195, 1.01, (1.755, 52.32)),
        (297.80535, d25, None),  # 25
        (502.32185, 4.418, (1.437, 95.1)),
        (-53.91016, 1.0, (1.85896, 22.73)),
        (-62.72133, d28, None),
        (0.0, 1.5, None),  # 29: stop
        (163.51214, 3.228, (1.883, 40.76)),  # 30
        (-177.57459, 0.121, None),
        (50.20348, 9.749, (1.48749, 70.24)),
        (-53.52075, 1.0, (1.8485, 43.79)),
        (149.20656, d34, None),
        (51.15807, 7.64, (1.55032, 75.5)),  # 35
        (-92.60719, 0.248, None),
        (470.64212, 1.2, (1.8485, 43.79)),
        (35.7656, 7.903, (1.84666, 23.83)),
        (-204.26511, 0.555, None),
        (47.834, 8.009, (1.55032, 75.5)),  # 40
        (-45.233, 1.1, (1.80809, 22.76)),
        (27.03128, 2.05, None),
        (38.27639, 11.072, (1.437, 95.1)),
        (-23.27462, 1.01, (1.673, 38.26)),
        (347.41025, 3.766, None),  # 45
        (-120.65944, 1.01, (1.717, 47.93)),
        (85.26234, 5.001, (1.80518, 25.43)),
        (-88.10932, 1.0, None),
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 39.063, None),  # 50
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
