"""Camera lens, 9 elements, 1 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    10: (-1.0, -0.6816726),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.368, 0.0667, 1.662),  # 1
    (0.912, 0.1425, None),
    (1.588, 0.0672, 1.435),
    (0.802, 0.4096, None),
    (1.129, 0.6026, 1.721),  # 5
    (-0.723, 0.0687, 1.73),
    (-1.88, 0.0014, None),
    (0.842, 0.0945, 1.731),
    (1.017, 0.186, None),
    (-2.439, 0.0455, 1.516),  # 10
    (1.086, 0.1476, None),
    (-1.205, 0.0343, 1.847),
    (1.3, 0.2574, 1.788),
    (-0.84, 0.002, None),
    (2.68, 0.1, 1.788),  # 15
    (-3.65657, 1.0336, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
