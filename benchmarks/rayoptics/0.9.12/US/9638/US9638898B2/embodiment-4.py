"""US9638898B2/embodiment-4: miniature camera lens, 5 elements, 3.927 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 3.927 / 2.41
HALF_FIELD = 35.992

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.9896, 0.5794, (1.535, 56.16)),
    (-11.5862, 0.023, None),
    (3.4089, 0.28, (1.635, 23.911)),
    (1.5053, 0.338, None),  # 5
    (5.2349, 0.444, (1.535, 56.16)),
    (-82.435, 0.5669, None),
    (4.1708, 0.5071, (1.535, 56.16)),
    (2.338, 0.2655, None),
    (1.0415, 0.5817, (1.535, 56.16)),  # 10
    (1.0059, 0.31, None),
    (0.0, 0.3, (1.517, 64.198)),
    (0.0, 0.6061, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.419e-02, 1.044e-03, -2.606e-02, -7.802e-03, 0.0, 0.0, 0.0),
    3: (0.0, 2.136e-02, -9.114e-02, 5.387e-02, -1.741e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.859e-02, 1.963e-02, 1.06e-03, 1.743e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.355e-01, 9.104e-02, -6.635e-02, 3.038e-02, 0.0, 0.0, 0.0),
    6: (0.0, -4.235e-02, 1.591e-02, -6.362e-03, 3.044e-03, 2.84e-03, 3.269e-03, -1.002e-03),
    7: (0.0, -5.046e-02, -3.24e-02, 3.952e-02, -3.934e-03, -9.838e-03, 6.026e-03, 1.288e-03),
    8: (0.0, 1.653e-02, -7.552e-02, 3.918e-02, -2.084e-02, 4.57e-03, 0.0, 0.0),
    9: (-54.2, 3.501e-02, -2.988e-02, 4.663e-03, -1.007e-03, 0.0, 0.0, 0.0),
    10: (-5.811, -1.15e-01, -2.995e-03, 1.418e-02, -9.493e-04, -8.722e-04, -1.338e-04, 5.943e-05),
    11: (-4.075, -9.008e-02, 1.957e-02, -3.245e-03, 3.758e-04, -1.061e-05, -8.592e-06, 1.045e-06),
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
