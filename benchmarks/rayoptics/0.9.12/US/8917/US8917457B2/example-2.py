"""US8917457B2/example-2: miniature camera lens, 5 elements, 4.956 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 4.956 / 2.88
HALF_FIELD = 36.366

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.571, 0.875, (1.5447, 56.15)),  # 1
    (15.189, 0.055, None),
    (0.0, 0.05, None),  # 3: stop
    (7.824, 0.1, (1.632, 23.41)),
    (1.95, 0.308, None),  # 5
    (40.312, 0.412, (1.632, 23.41)),
    (-17.171, 0.761, None),
    (-5.611, 1.021, (1.5447, 56.15)),
    (-1.402, 0.584, None),
    (-2.423, 0.45, (1.5447, 56.15)),  # 10
    (3.471, 0.44, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.8313, -1.0268e-02, -4.2689e-03, -4.3147e-03, 4.2401e-03, -2.4172e-03, -7.5305e-04),
    2: (68.651, 8.9811e-02, -2.9703e-02, 6.1974e-02, -1.1922e-02, 2.5853e-02, 1.7162e-02),
    4: (-70.0, -5.6006e-02, 1.071e-01, -1.7971e-01, 8.7586e-02, -2.3393e-03, 9.7877e-05),
    5: (-8.8402, 3.9474e-02, 7.2314e-02, -1.2762e-01, 9.1917e-02, -2.7951e-02, 2.616e-04),
    6: (70.0, -5.2533e-03, -3.9345e-03, 2.2647e-02, -9.9634e-03, 6.7941e-03, -5.7345e-03),
    7: (-70.0, -7.644e-04, 8.4281e-03, -1.8005e-02, 1.6989e-02, -4.8745e-03, -2.5855e-04),
    8: (3.2625, -1.6212e-02, 1.1989e-02, -2.2181e-03, -6.2548e-04, 4.6498e-04, -7.1685e-05),
    9: (-2.8792, -4.2948e-02, 1.0855e-02, -7.1437e-04, 4.395e-04, -7.5454e-05, -1.0303e-06),
    10: (-7.5911, -4.3692e-02, 1.1221e-02, -3.0259e-04, -1.7435e-04, 2.2224e-05, -8.5489e-07),
    11: (-22.43, -2.5878e-02, 4.0604e-03, -6.4925e-04, 7.1685e-05, -4.1703e-06, 9.6628e-08),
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
