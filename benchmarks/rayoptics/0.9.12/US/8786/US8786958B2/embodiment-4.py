"""US8786958B2/embodiment-4: zoom lens, 10 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d20
    1: (14.49, 3.6401, 41.0303, 16.7159, 2.024, 5.4788, 14.199236),
    2: (24.2343, 5.61665, None, 6.6005, 6.3838, 6.4162, 14.198426),
    3: (40.5307, 5.82481, None, 0.6, 13.2286, 8.2486, 14.197149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.0356e-04, -1.39133e-06, -2.73856e-07, 1.1276e-08, -1.90687e-10, 1.28187e-12),
    4: (0.0, 3.22844e-05, -9.15327e-07, -2.93196e-07, 1.12677e-08, -1.69835e-10, 9.65596e-13),
    7: (0.0, -5.82691e-05, 1.70467e-06, -7.80465e-08, 6.18181e-10, 0.0, 0.0),
    8: (0.0, 4.26627e-05, 1.17407e-06, -6.81667e-08, 5.47668e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -8.01334e-06, 1.49083e-07, 2.08059e-11, 0.0, 0.0),
    16: (0.0, 1.30958e-04, -7.85025e-06, 7.7232e-08, 1.16418e-09, 0.0, 0.0),
    17: (0.0, 1.10594e-04, -5.89232e-07, -5.31506e-09, 5.30193e-10, -1.6055e-11, 1.12977e-13),
    18: (0.0, 4.43715e-05, 8.72087e-07, -6.01224e-08, 1.54512e-09, -2.22912e-11, 1.10694e-13),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.3126, 0.65, (1.91082, 35.2)),  # 1
        (8.5261, 4.8079, None),
        (-16.4804, 0.3, (1.5825, 59.4)),
        (-1000.0, 0.2, None),
        (28.3832, 1.2995, (1.94595, 18)),  # 5
        (103.4754, d6, None),
        (11.9927, 2.1666, (1.772, 50)),
        (-106.1089, 1.0, None),
        (0.0, 2.1884, None),  # 9: stop
        (47.7874, 0.6686, (1.8061, 33.3)),  # 10
        (7.0367, 2.8204, (1.497, 81.6)),
        (-22.9528, 1.2, None),
        (29.1552, 1.2273, (1.53172, 48.8)),
        (-978.4133, d14, None),
        (1297.8202, 0.1, (1.854, 40.4)),  # 15
        (12.3826, d16, None),
        (-47.7489, 1.5313, (1.54, 56)),
        (-32.605, 0.2, None),
        (29.9999, 2.7911, (1.7495, 35)),
        (-1000.0, d20, None),  # 20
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
