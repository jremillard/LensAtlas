"""US10678020B2/example-5: miniature camera lens, 6 elements, 4.95 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4791, 1.0054, (1.544, 55.86)),  # 1
    (-5.2983, 0.0927, None),
    (-18.2778, 0.207, (1.661, 20.37)),  # 3: stop
    (2.9094, 0.2657, None),
    (-12.4692, 0.25, (1.661, 20.37)),  # 5
    (-14.3329, 0.7456, None),
    (-3.3439, 0.2, (1.544, 55.86)),
    (-180.0, 0.3031, None),
    (26.4563, 0.3352, (1.661, 20.37)),
    (-8.802, 0.07, None),  # 10
    (-6.4244, 0.3134, (1.535, 55.66)),
    (10.3528, 0.3, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.4183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.111225, 3.28634e-02, 8.942227e-03, -1.313532e-02, 1.956592e-02, -1.903804e-02, 9.796388e-03, -2.522822e-03),
    2: (2.086958, 2.442899e-02, 7.899165e-02, -2.088425e-01, 2.667493e-01, -2.040631e-01, 8.579791e-02, -1.534673e-02),
    3: (0.0, 4.175104e-02, 1.53348e-01, -2.61536e-01, -1.506498e-01, 1.02326e+00, -1.285722e+00, 5.571249e-01),
    4: (1.7632, 9.113837e-02, 2.021856e-01, -3.241485e-01, 2.87352e-01, 3.537278e-01, -1.209249e+00, 9.229111e-01),
    5: (0.0, 7.199941e-02, 3.142971e-02, -7.123846e-03, -1.273604e-01, 7.865593e-02, 0.0, 0.0),
    6: (0.0, -3.966212e-04, 1.607501e-02, -9.007016e-02, 2.857997e-02, -1.082376e-02, 0.0, 0.0),
    7: (6.468097, -4.316073e-01, 5.04146e-01, -1.918754e-01, -1.256212e-01, -3.591276e-02, 0.0, 0.0),
    8: (98.99756, -4.466089e-01, 6.093588e-01, -8.41334e-02, -2.020811e-01, 6.612772e-02, 0.0, 0.0),
    9: (0.0, -1.352393e-01, -3.437234e-01, 7.96862e-01, -9.441483e-01, 6.207939e-01, -1.669251e-01, 0.0),
    10: (46.16474, -8.835633e-02, -2.287806e-01, 3.351658e-01, -2.250045e-01, 8.10313e-02, -8.957964e-03, 0.0),
    11: (8.042867, -3.746254e-01, 4.629353e-01, -2.540986e-01, 7.46679e-02, -9.28103e-03, 0.0, 0.0),
    12: (45.24279, -3.541534e-01, 3.915224e-01, -2.490896e-01, 7.962751e-02, -1.078389e-02, 0.0, 0.0),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
