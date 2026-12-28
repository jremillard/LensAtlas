"""US12585087B2/example-5: wide-angle lens, 8 elements, 5.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.95 / 2.8
HALF_FIELD = 52.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.407, 0.65, (1.5439, 56)),  # 1
    (-5.451, 0.1, None),
    (-10.786, 0.6, (1.5316, 55.8)),
    (98.794, 0.33, None),
    (2.485, 0.5, (1.5316, 55.8)),  # 5
    (2.515, 0.62, None),
    (0.0, 0.1, None),  # 7: stop
    (12.199, 1.29, (1.5316, 55.8)),
    (-4.975, 0.26, None),
    (-9.899, 1.05, (1.5439, 56)),  # 10
    (-5.017, 0.53, None),
    (-2.532, 0.5, (1.6707, 19.3)),
    (-4.875, 0.52, None),
    (21.739, 1.01, (1.5439, 56)),
    (-2.631, 0.18, None),  # 15
    (5.114, 1.1, (1.5439, 56)),
    (1.629, 1.01, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.7366e-03, -3.86975e-04, 1.04575e-05, 0.0, 0.0),
    2: (0.0, 2.31772e-02, -1.79562e-03, 6.76999e-05, 0.0, 0.0),
    3: (0.0, 3.11776e-02, -1.95264e-03, 4.93023e-05, 0.0, 0.0),
    4: (0.0, 2.14908e-02, -8.3059e-04, -7.86853e-05, 0.0, 0.0),
    5: (0.0, -4.45087e-03, 7.94719e-04, -1.36434e-03, 0.0, 0.0),
    6: (0.0, -1.28146e-03, 3.52976e-03, -1.40989e-03, 0.0, 0.0),
    8: (0.0, -1.54143e-03, -4.85062e-04, -2.88392e-04, -1.06599e-05, 0.0),
    9: (0.0, -2.69867e-02, 2.264e-03, 1.1741e-04, -1.252e-04, 0.0),
    10: (0.0, -3.4985e-02, 2.55543e-03, 0.0, 0.0, 0.0),
    11: (0.0, -2.44834e-02, -5.41931e-04, 0.0, 0.0, 0.0),
    12: (0.0, -1.40846e-02, 5.39612e-03, -1.65705e-04, 0.0, 0.0),
    13: (0.0, -2.15427e-02, 5.03438e-03, -2.49745e-04, 0.0, 0.0),
    14: (0.0, 1.07811e-02, -1.34715e-03, 1.54898e-05, 0.0, 0.0),
    15: (-5.62876, 3.33588e-02, -4.02479e-03, 1.98832e-04, -3.9212e-06, 0.0),
    16: (-2.8155, -1.21176e-02, -1.84103e-04, 9.57561e-05, -5.21006e-06, 8.6169e-08),
    17: (-4.50949, -7.94993e-03, 5.20856e-04, -2.59464e-05, 6.93402e-07, -7.59255e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
