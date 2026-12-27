"""US8654242B2/example-2: miniature camera lens, 5 elements, 3.75 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.75 / 2.8
HALF_FIELD = 37.846

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.746, 0.566, (1.5447, 56.15)),
    (-4.101, 0.107, None),
    (3.103, 0.3, (1.632, 23.41)),
    (1.47, 0.521, None),  # 5
    (-6748.984, 0.864, (1.5447, 56.15)),
    (-2.223, 0.4, None),
    (-1.645, 0.443, (1.5447, 56.15)),
    (-0.92, 0.156, None),
    (8.36, 0.411, (1.5447, 56.15)),  # 10
    (0.846, 0.515, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.1117, -1.8191e-02, -5.4308e-02, 3.4677e-02, -7.3865e-02, 2.4202e-02, 5.6543e-03),
    3: (15.396, -1.9406e-02, 2.3212e-02, -6.0179e-02, 1.4252e-01, -1.9915e-01, 1.1852e-01),
    4: (-15.2, -8.851e-02, 7.8604e-02, -1.7892e-02, 8.7562e-03, -2.3182e-03, -1.849e-03),
    5: (-4.186, -1.9576e-02, 4.2524e-02, -2.0641e-02, 2.2937e-02, -1.5231e-02, 2.9694e-03),
    6: (30.0, -6.9152e-03, -3.1152e-03, 1.3145e-03, -2.1262e-03, 2.0959e-03, -3.7192e-04),
    7: (-2.8868, -2.5831e-02, -1.1871e-02, 3.4459e-03, -2.0246e-03, -2.9501e-04, 4.6201e-04),
    8: (-7.3834, -3.4679e-02, 2.7118e-02, -1.345e-02, -4.6523e-03, 3.1923e-03, -5.9057e-04),
    9: (-4.8827, -1.1909e-02, 2.7798e-02, -1.0126e-02, 1.5346e-03, 9.8706e-05, -4.0028e-05),
    10: (-30.711, -1.3353e-01, 3.1976e-02, 4.5637e-04, -8.194e-04, 6.9868e-05, -3.5054e-07),
    11: (-5.997, -7.0594e-02, 2.1525e-02, -4.8949e-03, 5.1455e-04, -2.0944e-05, 4.0703e-07),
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
