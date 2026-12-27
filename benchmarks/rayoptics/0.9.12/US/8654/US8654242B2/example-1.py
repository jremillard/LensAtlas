"""US8654242B2/example-1: miniature camera lens, 5 elements, 5.676 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 5.676 / 2.8
HALF_FIELD = 31.835

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.198, None),  # 1: stop
    (2.233, 0.719, (1.5447, 56.15)),
    (-10.845, 0.057, None),
    (8.923, 0.309, (1.632, 23.41)),
    (2.541, 1.153, None),  # 5
    (-8.649, 0.989, (1.5447, 56.15)),
    (-2.164, 0.434, None),
    (-1.236, 0.717, (1.5447, 56.15)),
    (-1.208, 0.365, None),
    (-13.767, 0.741, (1.5447, 56.15)),  # 10
    (2.216, 0.545, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.27712, 1.0727e-03, -9.7461e-04, 4.9097e-03, -3.5422e-03, 1.7884e-05, 9.0659e-04, 0.0),
    3: (30.0, 2.8807e-02, 4.4642e-03, -2.4924e-02, 3.666e-02, -2.7454e-02, 9.198e-03, 0.0),
    4: (9.1369, -3.1674e-02, 4.1982e-02, -5.9335e-02, 5.9406e-02, -3.2711e-02, 7.6099e-03, 0.0),
    5: (-3.471, -2.0407e-02, 2.8638e-02, 1.793e-03, -2.9256e-02, 3.9051e-02, -2.1808e-02, 4.4472e-03),
    6: (-30.0, -2.9093e-02, -2.0359e-02, 2.0323e-02, -1.7842e-02, 6.3347e-03, -7.779e-04, 0.0),
    7: (-2.1956, -2.689e-02, 3.6781e-03, -1.2738e-02, 8.5083e-03, -3.1449e-03, 4.4186e-04, 0.0),
    8: (-2.2049, -1.956e-02, 1.065e-02, -4.7651e-04, -9.6018e-04, 1.6999e-04, -7.3347e-06, 0.0),
    9: (-3.1011, -3.9066e-02, 2.1035e-02, -3.2228e-03, 1.9546e-04, -6.9519e-06, 1.439e-06, 0.0),
    10: (10.018, -3.2152e-02, 2.7496e-03, 3.7554e-04, -8.9298e-05, 1.285e-05, -7.8443e-07, 0.0),
    11: (-13.055, -2.0428e-02, 3.3677e-03, -7.8814e-04, 1.1238e-04, -9.0963e-06, 3.1728e-07, 0.0),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
