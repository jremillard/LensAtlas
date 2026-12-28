"""US12085695B2/embodiment-4: miniature camera lens, 10 elements, 8.05 mm, f/1.63. RayOptics
0.9.12.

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
EPD = 8.05 / 1.63
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.182918, 0.415, (1.545, 56)),  # 1
    (5.590409, 0.654, None),
    (0.0, -0.55, None),  # 3: stop
    (6.024501, 0.85, (1.545, 56)),
    (-46.483522, 0.073, None),  # 5
    (-47.565466, 0.28, (1.669, 19.5)),
    (17.642962, 0.42, None),
    (9.40768, 0.485, (1.544, 56)),
    (21.599204, -0.184, None),
    (0.0, 0.654, None),  # 10
    (-6.6677, 0.28, (1.566, 37.4)),
    (-7.4021, 0.4, None),
    (100.089067, 0.276, (1.66, 20.4)),
    (-10.3251, 0.1, None),
    (-11.2569, 0.361, (1.66, 20.4)),  # 15
    (18.587611, 0.305, None),
    (-9.564991, 0.729, (1.544, 56)),
    (-3.025011, 0.391, None),
    (-39.525692, 0.85, (1.669, 19.5)),
    (34.423726, 0.88, None),  # 20
    (13.421855, 1.05, (1.544, 56)),
    (2.814694, 0.8, None),
    (0.0, 0.42, (1.517, 64.2)),
    (0.0, 0.3635, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-0.4909841, -6.453834e-03, 3.148127e-03, -1.499032e-03, 3.885068e-04, -4.932672e-05, 2.25277e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-0.5553988, -1.885958e-02, 1.114241e-02, -4.260877e-03, 1.072213e-03, -1.392989e-04, 6.712457e-06, 0.0, 0.0, 0.0, 0.0),
    4: (2.272662, -1.500221e-02, 9.682356e-03, -3.710565e-03, 9.360889e-04, -1.274188e-04, 6.809639e-06, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 1.040247e-02, -8.491658e-03, 2.715768e-03, -4.327312e-04, 2.818076e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-23.30475, 1.021339e-02, -1.386002e-02, 6.332452e-03, -1.429332e-03, 1.665794e-04, -7.836771e-06, 0.0, 0.0, 0.0, 0.0),
    7: (-74.75164, -2.422253e-03, -5.654965e-03, 3.53793e-03, -8.768725e-04, 1.081911e-04, -5.136353e-06, 0.0, 0.0, 0.0, 0.0),
    8: (-47.45185, -4.59931e-03, -4.606895e-03, 1.928342e-03, -4.542311e-04, 5.814156e-05, -3.314966e-06, 0.0, 0.0, 0.0, 0.0),
    9: (-90.0, -9.303034e-03, -3.06122e-03, 8.970527e-04, -2.108903e-04, 2.96806e-05, -1.878779e-06, 0.0, 0.0, 0.0, 0.0),
    11: (1.436488, -1.40353e-03, -7.491454e-04, -5.14593e-06, 9.922056e-06, 7.03895e-14, 9.316036e-08, 0.0, 0.0, 0.0, 0.0),
    12: (2.01211, -1.488512e-03, 8.483159e-05, -3.238454e-05, -8.663146e-06, 1.9033e-07, -8.304096e-08, 0.0, 0.0, 0.0, 0.0),
    13: (1.859425, -1.686439e-02, 1.252812e-05, 7.536997e-04, -5.484827e-04, 1.520924e-04, -1.986347e-05, 9.996791e-07, 0.0, 0.0, 0.0),
    14: (5.081663, -1.981914e-03, -1.183395e-04, -2.737362e-06, -1.613707e-08, -1.426406e-07, -1.211804e-15, 0.0, 0.0, 0.0, 0.0),
    15: (4.344802, -1.02328e-03, -1.395301e-04, -2.092115e-05, -2.771201e-06, -2.595008e-07, 1.53039e-15, 0.0, 0.0, 0.0, 0.0),
    16: (40.25485, -1.415355e-02, -8.128491e-04, 7.29816e-04, -2.554428e-04, 4.364565e-05, -3.992242e-06, 1.52191e-07, 0.0, 0.0, 0.0),
    17: (9.918947, 7.310115e-03, -7.832244e-03, 2.871069e-03, -5.488602e-04, 6.81193e-05, -5.562289e-06, 2.120088e-07, 0.0, 0.0, 0.0),
    18: (-1.099728, 3.842552e-02, -2.667281e-02, 1.001771e-02, -2.459056e-03, 4.178645e-04, -4.571455e-05, 2.791168e-06, -7.08956e-08, 0.0, 0.0),
    19: (-90.0, 4.404511e-02, -2.775944e-02, 9.867781e-03, -2.536286e-03, 4.689995e-04, -5.974944e-05, 4.874057e-06, -2.270202e-07, 4.565949e-09, 0.0),
    20: (30.47385, 1.704753e-02, -7.074338e-03, 1.063338e-03, -5.990031e-05, -4.169698e-06, 9.190641e-07, -6.44785e-08, 2.23291e-09, -3.605315e-11, 1.806011e-13),
    21: (-0.351571, -4.229862e-02, 1.098297e-02, -2.671536e-03, 4.304134e-04, -4.282345e-05, 2.689054e-06, -1.073959e-07, 2.651217e-09, -3.687451e-11, 2.2028e-13),
    22: (-8.361251, -1.357648e-02, 2.574522e-03, -4.284599e-04, 4.99993e-05, -3.95473e-06, 2.092884e-07, -7.254996e-09, 1.573415e-10, -1.930083e-12, 1.019917e-14),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 4,
    3: 6,
    4: 8,
    5: 11,
    6: 13,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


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
