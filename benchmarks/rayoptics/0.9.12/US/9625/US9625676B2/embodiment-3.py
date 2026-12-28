"""US9625676B2/embodiment-3: wide-angle lens, 5 elements, 3.04 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.04 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.01439, 0.750426, (1.514, 56.8)),  # 1
    (2.0407, 3.602079, None),
    (0.0, -0.41192, None),  # 3: stop
    (2.45222, 0.895428, (1.565, 58)),
    (6.7059, 0.560941, None),  # 5
    (16.39663, 0.932245, (1.565, 58)),
    (-6.07374, 0.656244, None),
    (4.42136, 1.816338, (1.565, 58)),
    (-2.38293, 0.404703, None),
    (-1.64664, 0.644876, (1.65, 21.4)),  # 10
    (23.53223, 0.1, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.340754, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.188212, 7.68638e-04, 4.63031e-04, 3.17897e-05, -1.7736e-05, 1.62062e-06, -4.91604e-08),
    2: (-1.927558, 3.07042e-02, -3.56515e-03, 2.06226e-03, -1.57112e-04, -4.694e-05, 7.39998e-06),
    4: (-6.483417, 5.43977e-02, -7.98057e-03, -3.53704e-04, 2.84484e-03, -1.02505e-03, 1.91368e-04),
    5: (17.661231, 7.24169e-03, -8.35956e-03, 1.30343e-02, -6.95135e-03, 1.36626e-03, 3.5883e-04),
    6: (-50.0, -2.98521e-02, -7.17571e-03, 4.28411e-03, -5.49235e-03, 1.23207e-03, -4.10727e-04),
    7: (-35.446479, -6.31537e-02, 6.03804e-03, 4.67416e-03, -8.03112e-03, 3.31979e-03, -5.3568e-04),
    8: (-31.675225, -1.90351e-03, -1.80684e-03, -1.67035e-03, 4.79102e-04, -5.59413e-05, 3.7044e-07),
    9: (-2.470764, -2.34691e-04, 2.48121e-03, -5.86228e-04, -1.95503e-04, 1.88094e-05, 1.13259e-06),
    10: (-1.570351, -4.25006e-04, -1.59178e-04, -3.75218e-05, -9.21011e-05, -1.1018e-05, 3.53632e-06),
    11: (49.288992, -4.6257e-03, -7.10887e-04, 3.42924e-05, 2.8873e-06, 3.68463e-07, -4.74132e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
