"""US12025777B2/embodiment-9: miniature camera lens, 8 elements, 4.19 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 4.19 / 1.78
HALF_FIELD = 43.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-8.276, 0.537, (1.566, 37.4)),  # 1
    (-7.242, 0.494, None),
    (0.0, -0.228, None),  # 3: stop
    (3.054, 0.612, (1.545, 56.1)),
    (-13.321, 0.036, None),  # 5
    (4.941, 0.25, (1.65, 21.5)),
    (3.678, 0.607, None),
    (-9.023, 0.325, (1.68, 18)),
    (-47.322, 0.03, None),
    (85.797, 0.532, (1.544, 56)),  # 10
    (29.732, 0.335, None),
    (6.686, 0.38, (1.566, 37.4)),
    (8.569, 0.078, None),
    (1.836, 0.497, (1.544, 56)),
    (3.792, 0.76, None),  # 15
    (2.649, 0.435, (1.566, 37.4)),
    (1.248, 0.478, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (14.72, -1.0523e-02, 6.6134e-03, -1.0543e-04, -1.2616e-04, -2.3705e-06, 4.0792e-06, 0.0, 0.0, 0.0),
    2: (-5.3696, -1.5285e-02, 2.0039e-02, -7.2374e-03, 2.7419e-03, -6.7717e-04, 9.7495e-05, 0.0, 0.0, 0.0),
    4: (-0.86074, -2.1011e-02, 2.2012e-02, -3.1401e-02, 3.241e-02, -1.7702e-02, 4.1894e-03, 0.0, 0.0, 0.0),
    5: (16.416, -1.3508e-01, 2.2754e-01, -2.7403e-01, 2.1988e-01, -1.0874e-01, 2.9077e-02, -2.8193e-03, 0.0, 0.0),
    6: (-41.071, -6.9889e-02, 1.6186e-01, -1.8202e-01, 1.4227e-01, -7.688e-02, 2.5012e-02, -3.63e-03, 0.0, 0.0),
    7: (-9.5417, -4.8414e-03, -2.0646e-02, 4.971e-02, -5.7916e-02, 3.0752e-02, -8.6134e-03, 9.3753e-04, 0.0, 0.0),
    8: (35.188, -7.1168e-02, -2.7534e-02, 1.4163e-02, 1.0882e-02, -8.3422e-03, 1.5862e-03, 0.0, 0.0, 0.0),
    9: (-1.0, 1.9072e-02, -1.4909e-01, 1.4745e-01, -7.4766e-02, 2.1834e-02, -2.7419e-03, 0.0, 0.0, 0.0),
    10: (50.0, 5.8111e-02, -1.0684e-01, 9.8414e-02, -4.9365e-02, 1.2662e-02, -1.2531e-03, 0.0, 0.0, 0.0),
    11: (-1.0, -7.713e-02, 5.306e-02, -2.8807e-02, 6.5403e-03, 1.252e-03, -1.1499e-03, 2.1125e-04, 0.0, 0.0),
    12: (-80.0, -7.2245e-03, 2.2355e-02, -1.5924e-02, 3.794e-03, -2.052e-04, -1.0036e-04, 1.401e-05, 0.0, 0.0),
    13: (-1.0, -1.3652e-01, 1.2489e-01, -6.6963e-02, 2.1659e-02, -4.507e-03, 6.0105e-04, -4.5512e-05, 1.3954e-06, 0.0),
    14: (-5.9478, 1.6323e-02, -1.3851e-02, -6.6507e-03, 4.4145e-03, -1.3569e-03, 2.5903e-04, -2.589e-05, 9.8998e-07, 0.0),
    15: (0.002528, 8.5469e-02, -7.5417e-02, 2.5761e-02, -5.628e-03, 8.7387e-04, -9.4673e-05, 6.2401e-06, -1.8325e-07, 0.0),
    16: (-6.1312, -2.1803e-01, 1.221e-01, -5.5031e-02, 1.8354e-02, -4.0181e-03, 5.5479e-04, -4.6628e-05, 2.1843e-06, -4.384e-08),
    17: (-4.0669, -1.2033e-01, 6.5486e-02, -2.5072e-02, 6.2543e-03, -1.0141e-03, 1.0621e-04, -6.9256e-06, 2.5548e-07, -4.0696e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
