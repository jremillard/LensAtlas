"""Zoom lens, 7 elements, 29.02 to 53.91 mm, f/4.63 to 7.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (7.15, 10.031655),
    2: (2.79, 32.826983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.35232839, 5.1717118e-05, 2.2918629e-06, -5.346511e-08, -6.035396e-10),
    2: (0.0007774, 0.0003590477, 4.9073562e-06, 6.2935548e-08, -1.1480423e-09),
    9: (-0.10687788, 0.00018966194, 2.4385422e-06, -1.8532359e-08, 1.0384508e-09),
    10: (-0.00314293, 1.8368083e-05, 6.6685513e-07, -2.2503411e-08, 6.5933904e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.239, 1.42, 1.76618),  # 1
        (198.271, 1.45, None),
        (51.503, 1.36, 1.78988),
        (25.752, 2.47, 1.485),
        (-25.754, 0.15, None),  # 5
        (50.0, 3.03, 1.48749),
        (-9.551, 0.8, None),
        (0.0, d8, None),
        (-60.253, 1.8, 1.4902),
        (-1978.114, 0.4, None),  # 10
        (-5753.475, 1.85, 1.67652),
        (-38.349, 3.3, None),
        (-7.528, 1.15, 1.80035),
        (-26.038, d14, None),  # 14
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
