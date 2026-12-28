"""US9482848B2/embodiment-3: miniature camera lens, 5 elements, 3.675 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.675 / 1.6
HALF_FIELD = 38.0001

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.376145, None),  # 1: stop
    (1.45981, 0.567437, (1.565, 58)),
    (4.31375, 0.249005, None),
    (-2.00494, 0.2, (1.65, 21.4)),
    (-3.16999, 0.05, None),  # 5
    (1.85184, 0.2, (1.65, 21.4)),
    (2.30872, 0.427644, None),
    (-2.76127, 0.748695, (1.565, 58)),
    (-1.04596, 0.344334, None),
    (-2.11786, 0.317369, (1.535, 55.7)),  # 10
    (3.7405, 0.1, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 1.045516, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.173696, 1.96911e-05, 2.30876e-02, -5.12499e-02, 3.2668e-02, 1.00474e-02, -3.40103e-02),
    3: (-14.265294, -1.99113e-03, -5.01571e-02, -3.42535e-03, -1.66254e-02, -9.31697e-03, 1.51508e-02),
    4: (-20.347465, 1.47326e-02, 3.68818e-02, 1.57622e-02, -1.54077e-02, -2.66021e-02, 4.68441e-02),
    5: (4.612685, 1.43585e-01, 2.59978e-02, -3.24951e-02, 6.73854e-02, -3.40724e-03, -5.62357e-02),
    6: (-13.821092, -1.1856e-01, -1.21595e-01, -7.46456e-02, -5.35562e-02, 1.51972e-01, -5.05365e-02),
    7: (-2.622983, -1.36574e-01, -9.49082e-02, 2.98285e-02, 4.78483e-02, -5.69399e-02, 7.57389e-02),
    8: (0.321708, 1.12813e-02, 4.65932e-02, -4.59593e-02, 1.13037e-02, 2.20902e-02, -9.91614e-03),
    9: (-3.087293, -5.32657e-02, -8.03051e-03, 1.8095e-02, -2.02981e-03, -1.43493e-03, 2.74401e-04),
    10: (-16.943551, -6.36504e-02, -4.90486e-02, 4.88041e-03, -5.79594e-03, 1.64327e-02, -8.61228e-03),
    11: (0.875474, -1.1109e-01, 1.19319e-02, -1.22885e-03, -4.97975e-06, -3.6065e-05, -3.33284e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
