"""US12228702B2/example-8: miniature camera lens, 7 elements, 6.78 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 6.78 / 1.95
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.44, None),  # 1: stop
    (2.6031, 0.5415, (1.535, 55.69)),
    (4.4442, 0.2006, None),
    (4.2538, 0.6961, (1.535, 55.69)),
    (24.772, 0.0524, None),  # 5
    (15.0911, 0.2988, (1.671, 19.24)),
    (5.7244, 0.4912, None),
    (150.0, 0.4239, (1.671, 19.24)),
    (100.0, 0.6503, None),
    (18.1471, 0.5267, (1.535, 55.69)),  # 10
    (-66.0832, 0.549, None),
    (3.8255, 0.5492, (1.671, 19.24)),
    (3.7658, 0.721, None),
    (36.5003, 0.6872, (1.535, 55.69)),
    (3.4226, 0.45, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.785555, -1.477312e-02, 6.31037e-02, -1.19398e-01, 1.32519e-01, -9.226315e-02, 4.028445e-02, -1.069355e-02, 1.576798e-03, -9.921431e-05),
    3: (-17.54548, 2.975338e-03, 8.613362e-03, -3.039087e-02, 4.432896e-02, -3.686254e-02, 1.861251e-02, -5.518079e-03, 8.719519e-04, -5.668911e-05),
    4: (-1.365698, -3.350378e-02, 9.090652e-02, -1.881477e-01, 2.509223e-01, -2.086369e-01, 1.096955e-01, -3.539096e-02, 6.40842e-03, -5.012843e-04),
    5: (0.0, -8.31838e-02, 1.174541e-01, -9.73403e-02, 2.647463e-02, 2.988614e-02, -3.618076e-02, 1.759065e-02, -4.208754e-03, 4.006141e-04),
    6: (0.0, -5.758537e-02, 8.969063e-02, -3.497165e-02, -5.726996e-02, 9.638503e-02, -6.91342e-02, 2.783677e-02, -6.098659e-03, 5.634462e-04),
    7: (8.19744, -2.726326e-02, 1.001036e-01, -1.711812e-01, 1.901276e-01, -1.327229e-01, 5.368984e-02, -1.000773e-02, -7.140641e-05, 2.090848e-04),
    8: (0.0, -1.28029e-02, -9.347525e-02, 2.234862e-01, -3.150695e-01, 2.791393e-01, -1.563688e-01, 5.356594e-02, -1.018471e-02, 8.186439e-04),
    9: (0.0, -3.124508e-02, -9.167124e-03, 2.382962e-02, -3.267528e-02, 2.725587e-02, -1.379165e-02, 4.127454e-03, -6.631994e-04, 4.366513e-05),
    10: (47.29962, 2.281568e-02, -4.380777e-02, 3.638761e-02, -2.032862e-02, 7.046718e-03, -1.517495e-03, 1.976034e-04, -1.419008e-05, 4.301586e-07),
    11: (87.32535, 2.370163e-02, -3.768592e-02, 2.726783e-02, -1.219694e-02, 3.328122e-03, -5.557174e-04, 5.563538e-05, -3.076089e-06, 7.236326e-08),
    12: (0.0, -1.133923e-02, -1.927824e-02, 7.417671e-03, -1.438673e-03, 1.143134e-04, 3.415916e-06, -1.167047e-06, 6.814305e-08, -1.251775e-09),
    13: (0.0, -1.354573e-02, -1.580575e-02, 6.63949e-03, -1.616179e-03, 2.546766e-04, -2.590541e-05, 1.625391e-06, -5.655775e-08, 8.25134e-10),
    14: (44.32099, -7.438362e-02, 1.311701e-02, -8.715081e-04, -1.079261e-05, 5.910517e-06, -4.403856e-07, 1.636313e-08, -3.175587e-10, 2.571453e-12),
    15: (-16.28168, -3.319915e-02, 2.049367e-03, 8.990471e-04, -2.235567e-04, 2.393066e-05, -1.440038e-06, 5.040712e-08, -9.588373e-10, 7.66772e-12),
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
