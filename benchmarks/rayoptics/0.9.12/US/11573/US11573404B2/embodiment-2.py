"""US11573404B2/embodiment-2: miniature camera lens, 6 elements, 5.55 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.55 / 1.9
HALF_FIELD = 39.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.623, None),  # 1: stop
    (1.919, 0.888, (1.5444, 55.82)),
    (7.203, 0.089, None),
    (5.867, 0.32, (1.67, 19.39)),
    (3.23, 0.399, None),  # 5
    (15.566, 0.4, (1.5835, 30.27)),
    (11.541, 0.143, None),
    (41.321, 0.4, (1.6153, 25.94)),
    (146.628, 0.313, None),
    (-22.265, 1.039, (1.5444, 55.82)),  # 10
    (-3.815, 0.755, None),
    (4.498, 0.608, (1.5346, 55.69)),
    (1.673, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.331, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.76722, 6.2275e-03, 5.0672e-02, -1.2918e-01, 1.9701e-01, -1.8142e-01, 1.0428e-01, -3.6975e-02, 7.504e-03, -6.7982e-04),
    3: (0.0, -8.1175e-02, 1.6183e-01, -3.082e-01, 4.6777e-01, -4.815e-01, 3.1788e-01, -1.2875e-01, 2.9118e-02, -2.825e-03),
    4: (0.0, -8.9462e-02, 1.4202e-01, -1.8149e-01, 2.4777e-01, -2.6287e-01, 1.8479e-01, -7.9467e-02, 1.8924e-02, -1.9235e-03),
    5: (0.0, -3.87e-02, 1.3135e-01, -3.1071e-01, 6.8084e-01, -9.6294e-01, 8.6236e-01, -4.7241e-01, 1.4559e-01, -1.9002e-02),
    6: (0.0, -7.6518e-02, 1.0529e-01, -3.0821e-01, 5.9305e-01, -7.4618e-01, 5.9707e-01, -2.8805e-01, 7.5986e-02, -8.1632e-03),
    7: (0.0, -1.0769e-01, 6.3759e-02, -2.5541e-02, -1.4109e-01, 3.0995e-01, -3.0169e-01, 1.6534e-01, -4.8969e-02, 6.0363e-03),
    8: (0.0, -1.2702e-01, 1.497e-01, -2.3577e-01, 2.6312e-01, -2.0332e-01, 1.2019e-01, -4.989e-02, 1.2054e-02, -1.2404e-03),
    9: (0.0, -8.6178e-02, 8.9464e-02, -9.3991e-02, 7.7536e-02, -3.9715e-02, 1.2491e-02, -2.4116e-03, 2.6705e-04, -1.3208e-05),
    10: (0.0, -4.9029e-02, 3.1351e-02, -2.2687e-02, 1.1328e-02, -3.1864e-03, 4.5432e-04, -1.5165e-05, -3.5142e-06, 3.0838e-07),
    11: (0.0, -2.4537e-02, 2.0522e-02, -1.112e-02, 4.5908e-03, -1.5159e-03, 3.9386e-04, -6.9667e-05, 6.9777e-06, -2.9038e-07),
    12: (-1.0, -1.6385e-01, 7.1288e-02, -2.2193e-02, 4.8491e-03, -7.0476e-04, 6.6115e-05, -3.8401e-06, 1.2561e-07, -1.7713e-09),
    13: (-5.6281, -6.3915e-02, 2.5282e-02, -6.9516e-03, 1.2942e-03, -1.6366e-04, 1.3746e-05, -7.2883e-07, 2.1974e-08, -2.8615e-10),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
