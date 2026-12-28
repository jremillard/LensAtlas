"""US12050307B2/example-2: wide-angle lens, 7 elements, 6.82 mm, f/1.94. RayOptics 0.9.12.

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
EPD = 6.82 / 1.94
HALF_FIELD = 49.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.484, None),  # 1: stop
    (2.8854, 0.7007, (1.535, 55.69)),
    (6.1968, 0.4742, None),
    (21.7548, 0.7551, (1.535, 55.69)),
    (-6.9186, 0.05, None),  # 5
    (-11.1731, 0.36, (1.671, 19.24)),
    (136.4188, 0.4954, None),
    (-21.9113, 0.5737, (1.671, 19.24)),
    (-12.4281, 0.8164, None),
    (23.1701, 0.6908, (1.535, 55.69)),  # 10
    (51.0009, 0.2772, None),
    (7.7906, 0.7, (1.588, 28.36)),
    (7.862, 0.3437, None),
    (8.1687, 0.795, (1.567, 37.4)),
    (2.5975, 0.8228, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.118314, 9.356591e-04, 3.324337e-03, -2.672262e-03, -2.947201e-03, 5.803605e-03, -4.07107e-03, 1.452578e-03, -2.639352e-04, 1.944959e-05),
    3: (-0.9752002, -2.845089e-03, -8.983574e-03, 1.613378e-02, -2.096044e-02, 1.634607e-02, -7.848606e-03, 2.271579e-03, -3.606716e-04, 2.409713e-05),
    4: (0.0, -7.228391e-03, -1.385607e-02, 2.653038e-02, -3.277098e-02, 2.535734e-02, -1.222518e-02, 3.596159e-03, -5.901112e-04, 4.126645e-05),
    5: (0.0, -2.359049e-02, -2.484398e-04, 8.774285e-03, -1.084961e-02, 7.80333e-03, -3.603753e-03, 1.035634e-03, -1.678908e-04, 1.170926e-05),
    6: (0.0, -1.423636e-02, 5.143378e-03, -7.561841e-03, 9.829884e-03, -7.82136e-03, 3.680769e-03, -1.014437e-03, 1.557129e-04, -1.02946e-05),
    7: (0.0, 5.034332e-03, -1.761604e-02, 2.595932e-02, -2.702194e-02, 1.826918e-02, -8.042295e-03, 2.225569e-03, -3.499142e-04, 2.399361e-05),
    8: (0.0, -5.160811e-03, -5.031542e-03, -3.959487e-03, 1.009102e-02, -9.59213e-03, 4.9586e-03, -1.492261e-03, 2.448412e-04, -1.690466e-05),
    9: (0.0, 2.029738e-03, -1.430169e-02, 1.201049e-02, -7.671168e-03, 3.401422e-03, -9.955019e-04, 1.798931e-04, -1.786443e-05, 7.371716e-07),
    10: (0.0, 2.460999e-02, -1.357977e-02, 3.707205e-03, -1.087188e-03, 2.562785e-04, -4.039355e-05, 3.777853e-06, -1.829099e-07, 3.433923e-09),
    11: (0.0, 4.079081e-02, -1.41745e-02, 2.64768e-03, -3.541617e-04, 3.627158e-05, -2.881141e-06, 1.626569e-07, -5.522652e-09, 8.219256e-11),
    12: (0.0, 1.961792e-02, -1.295266e-02, 2.79426e-03, -3.621605e-04, 3.04383e-05, -1.665913e-06, 5.749559e-08, -1.13927e-09, 9.88693e-12),
    13: (0.0, 2.583753e-02, -1.256787e-02, 2.543911e-03, -3.178701e-04, 2.578193e-05, -1.348869e-06, 4.359434e-08, -7.867285e-10, 6.038105e-12),
    14: (0.0, -2.84403e-02, 5.980786e-03, -7.175813e-04, 5.449568e-05, -2.699968e-06, 8.559998e-08, -1.655139e-09, 1.765595e-11, -7.925614e-14),
    15: (-7.781156, -1.570759e-02, 1.861939e-03, -1.198311e-04, 4.800288e-06, -1.237153e-07, 1.913468e-09, -1.352903e-11, -2.289721e-14, 6.50965e-16),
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
