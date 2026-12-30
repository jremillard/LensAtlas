"""Camera lens, 12 elements, 27 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 9.77757e-06, -1.86856e-10, 3.61428e-11, -7.97773e-14, 9.5711e-17),
    17: (-1.0, -3.98939e-05, -3.97571e-08, -4.9476e-10, 2.83561e-12, -2.0949e-14),
    21: (1.6936, 0.00010381, -7.47656e-07, 5.22059e-09, -2.3293e-11, 4.6411e-14),
    23: (0.0, -6.38484e-05, 4.30545e-07, -2.33889e-09, 8.08344e-12, -1.2063e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (397.0808, 2.5, 1.655234),  # 1
    (41.1626, 4.3963, None),
    (63.8851, 2.0, 1.556354),
    (19.8504, 11.8696, None),
    (-335.912, 3.4498, 1.891325),  # 5
    (-92.0502, 2.6562, None),
    (-66.8872, 1.9012, 1.62004),
    (29.5548, 8.8222, 1.8515),
    (-2141.5083, 1.8071, None),
    (44.7902, 5.3588, 1.8515),  # 10
    (-299.4337, 5.9402, None),
    (0.0, 0.0, None),
    (44.5714, 5.4239, 1.49782),
    (-78.9223, 2.8047, 1.80518),
    (160.0738, 4.0055, None),  # 15
    (0.0, 8.4916, None),
    (-46.7376, 2.0809, 1.860999),
    (-42.7565, 1.393, None),
    (262.5587, 7.2654, 1.49782),
    (-18.8498, 3.8298, None),  # 20
    (-30.1253, 1.3, 1.68948),
    (40.4709, 1.9883, None),
    (37.2836, 3.3332, 1.80835),
    (0.0, 19.7825, None),
    (0.0, 1.6, 1.5168),  # 25
    (0.0, 1.0059, None),  # 26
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
print(json.dumps(out))
