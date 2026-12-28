"""US8934179B2/embodiment-4: miniature camera lens, 5 elements, 4 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4 / 2.2
HALF_FIELD = 35.536

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.225, None),  # 1: stop
    (1.714, 0.617, (1.535, 56.16)),
    (-7.181, 0.023, None),
    (7.867, 0.28, (1.635, 23.91)),
    (1.864, 0.377, None),  # 5
    (6.208, 0.436, (1.535, 56.16)),
    (7.014, 0.278, None),
    (6.053, 0.55, (1.535, 56.16)),
    (50.0, 0.263, None),
    (2.227, 0.84, (1.535, 56.16)),  # 10
    (1.456, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.66, 3.944e-02, -3.645e-02, 5.301e-02, -5.023e-02, 0.0, 0.0, 0.0),
    3: (0.0, 1.223e-01, -1.438e-01, 5.707e-03, 1.473e-02, 0.0, 0.0, 0.0),
    4: (0.0, 4.176e-02, 4.942e-02, -1.905e-01, 1.167e-01, 1.13e-03, 0.0, 0.0),
    5: (-0.3348, -9.291e-02, 2.739e-01, -3.065e-01, 1.623e-01, -1.734e-02, 0.0, 0.0),
    6: (0.0, -1.365e-01, 8.053e-02, 7.214e-03, -4.762e-02, 5.334e-02, -1.668e-02, 0.0),
    7: (-89.49, -1.148e-01, -3.033e-02, 1.765e-03, 2.057e-02, 0.0, 0.0, 0.0),
    8: (-21.28, 5.853e-02, -9.973e-02, -1.736e-02, 1.296e-02, 9.31e-04, -1.363e-03, 0.0),
    9: (0.0, -4.184e-02, 9.287e-02, -1.04e-01, 4.104e-02, -6.824e-03, 0.0, 0.0),
    10: (0.0, -3.015e-01, 9.151e-02, -4.778e-03, -4.021e-03, -6.595e-04, 0.0, 0.0),
    11: (-3.428, -1.315e-01, 5.033e-02, -1.433e-02, 2.562e-03, -2.475e-04, 4.77e-06, 6.12e-07),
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
