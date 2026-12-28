"""US9513464B2/embodiment-1: miniature camera lens, 4 elements, 3.438 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.438 / 2.23
HALF_FIELD = 39.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.466388, 0.464, (1.535, 56.07)),  # 1: stop
    (7.91448, 0.382, None),
    (-5.940659, 0.397, (1.535, 56.07)),
    (-1.551401, 0.07, None),
    (-0.994576, 0.71, (1.642, 22.46)),  # 5
    (-1.683933, 0.286, None),
    (2.406736, 0.873, (1.535, 56.07)),
    (1.36664, 0.213, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.82, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.595426, -4.32552e-04, 1.103749e+00, -8.796867e+00, 3.981982e+01, -1.102573e+02, 1.900642e+02, -2.000279e+02, 1.179848e+02, -3.023405e+01),
    2: (-7.056632, -2.633963e-02, 2.088207e-02, -1.122861e-01, -7.137813e-01, 2.236312e+00, -2.756305e+00, 1.55708e+00, -2.06019e+00, 2.02963e+00),
    3: (-28.20679, -1.367865e-01, 3.135755e-01, -6.149514e+00, 3.883332e+01, -1.463622e+02, 3.339863e+02, -4.56651e+02, 3.436469e+02, -1.084572e+02),
    4: (-1.88574, -9.74526e-02, -1.032177e+00, 8.01623e+00, -4.215882e+01, 1.282874e+02, -2.229568e+02, 2.185571e+02, -1.124538e+02, 2.357571e+01),
    5: (0.1013988, 2.504976e-01, -1.640463e+00, 1.3547e+01, -6.223343e+01, 1.757259e+02, -2.959459e+02, 2.891641e+02, -1.509364e+02, 3.243879e+01),
    6: (-34.60337, -9.580611e-01, 3.303418e+00, -8.544412e+00, 1.602487e+01, -2.036011e+01, 1.703516e+01, -8.966359e+00, 2.684766e+00, -3.481557e-01),
    7: (-48.60907, -2.043197e-01, 6.516636e-02, 4.863926e-02, -7.086809e-02, 3.815824e-02, -1.03293e-02, 1.413303e-03, -8.701682e-05, 1.566415e-06),
    8: (-7.091499, -8.148585e-02, 3.050566e-02, -8.218175e-03, 1.186528e-03, -1.305021e-04, 2.886943e-05, -6.459004e-06, 6.571792e-07, -2.325503e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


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
