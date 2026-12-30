"""Ultra wide projection lens with a curved mirror, 6.1 mm, F/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.87674, 6.66165e-09, 2.85628e-13, -2.54281e-18, 0.0),
    3: (-12.16085, -1.38944e-09, 1.06919e-13, -3.09915e-19, -2.48671e-23),
    4: (1.87674, 6.66165e-09, 2.85628e-13, -2.54281e-18, 0.0),
    6: (-0.74094, 3.96352e-06, -1.87065e-09, 4.54798e-12, -4.09213e-15),
    16: (-28164.26895, -5.04107e-06, 1.33506e-08, -8.17436e-11, 1.94347e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -160.0, "mirror"),  # 1
    (-420.456, -15.0, 1.49744),
    (-195.142, 15.0, "mirror"),
    (-420.456, 169.096, None),
    (264.203, 2.967, 1.5251),  # 5
    (29.646, 19.851, None),
    (-42.773, 2.318, 1.84666),
    (156.162, 20.759, None),
    (-299.067, 19.069, 1.834),
    (-60.988, 0.55, None),  # 10
    (94.898, 14.834, 1.834),
    (463.486, 70.677, None),
    (1354.292, 25.988, 1.713),
    (-247.044, 0.1, None),
    (0.0, 6.107, None),  # 15
    (-1310.269, 5.945, 1.8016),
    (177.164, 2.825, None),
    (-149.539, 2.559, 1.80518),
    (165.53, 0.507, None),
    (61.961, 8.767, 1.497),  # 20
    (-46.823, 0.107, None),
    (62.575, 2.559, 1.8061),
    (38.15, 25.407, None),
    (127.422, 8.203, 1.497),
    (-91.242, 0.107, None),  # 25
    (121.089, 9.268, 1.497),
    (-76.718, 5.0, None),
    (0.0, 35.5, 1.5168),
    (0.0, 23.0, 1.84666),
    (0.0, 1.0, 1.4601),  # 30
    (0.0, 0.7, 1.5168),
    (0.0, 1.606313, None),  # 32
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
