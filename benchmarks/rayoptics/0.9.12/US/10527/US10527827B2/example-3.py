"""US10527827B2/example-3: 24-element zoom lens at four positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, d13, d20, d23, d26, d32
    (7.842, 1.87, 0.968, 1.477, 67.336, 11.881, 35.155),
    (24.232, 1.87, 34.256, 5.563, 14.313, 17.693, 44.993),
    (74.736, 1.87, 55.379, 4.295, 2.274, 14.29, 40.579),
    (174.097, 2.76, 61.967, 1.728, 3.99, 1.124, 48.009),
]

ASPHERES = {  # K, A4 to A18
    4: (-0.01357009, -1.2905319e-07, 2.9660494e-10, -8.5588864e-13, 1.5729572e-15,
        -1.7906831e-18, 1.2090092e-21, -4.4050199e-25, 6.6384973e-29),
    11: (0.0, -1.6005169e-07, 2.6490166e-10, -8.1538562e-13, 1.5750613e-15,
         -1.8746534e-18, 1.327105e-21, -5.1131726e-25, 8.2521727e-29),
    14: (0.0, 1.9064115e-07, 1.2650789e-08, -2.7535894e-10, 9.6161993e-13,
         4.2808537e-14, -6.3396129e-16, 3.3481687e-18, -6.2120297e-21),
}  # fmt: skip


def rows(d13, d20, d23, d26, d32):
    """Radius (0 is flat), thickness, glass."""
    return [
        (-218.24337, 2.0, (1.738, 32.26)),
        (134.72947, 0.828, (1.62342, 22.44)),
        (152.97471, 6.535, None),
        (326.6356, 7.104, (1.43387, 95.18)),
        (-215.15401, 0.12, None),
        (231.06461, 7.326, (1.43387, 95.18)),
        (-257.84509, 8.377, None),
        (178.9849, 6.458, (1.43387, 95.18)),
        (-346.1995, 0.12, None),
        (136.19176, 5.674, (1.53775, 74.7)),
        (-11525.36242, 0.724, None),
        (70.14769, 4.601, (1.72916, 54.68)),
        (120.29784, d13, None),
        (120.71927, 0.8, (2.001, 29.13)),
        (18.40896, 4.31, None),
        (-72.27131, 0.8, (1.95375, 32.32)),
        (148.38172, 1.342, None),
        (-60.59069, 4.886, (1.89286, 20.36)),
        (-14.10729, 0.8, (1.95375, 32.32)),
        (791.14922, d20, None),
        (96.71852, 3.348, (1.8, 29.84)),
        (-35.06937, 0.8, (1.90366, 31.31)),
        (-55.23663, d23, None),
        (-32.45516, 0.81, (1.834, 37.21)),
        (49.90813, 2.852, (1.89286, 20.36)),
        (-89.76807, d26, None),
        (0.0, 2.0, None),  # 27, stop
        (-514.00582, 2.966, (1.8061, 40.93)),
        (-47.25718, 0.12, None),
        (59.26428, 5.935, (1.51633, 64.14)),
        (-39.34871, 0.8, (1.95375, 32.32)),
        (-275.97713, d32, None),
        (157.10215, 4.145, (1.58913, 61.13)),
        (-51.5983, 1.984, None),
        (44.43431, 5.302, (1.48749, 70.24)),
        (-59.60488, 0.8, (1.95375, 32.32)),
        (52.09253, 1.503, None),
        (86.45489, 5.72, (1.48749, 70.24)),
        (-28.62741, 0.8, (1.95375, 32.32)),
        (-75.38305, 2.064, None),
        (103.05816, 3.348, (1.69895, 30.13)),
        (-65.49039, 0.3, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 10.437, None),
    ]


def focal_length(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 27:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {}
for position, (focal, f_number, *spaces) in enumerate(POSITIONS, start=1):
    out[f"f_{position}"] = focal_length(rows(*spaces), focal / f_number)
print(json.dumps(out))
