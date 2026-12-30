# Infrared dot projector lens f/2.87, 3.49 mm, embodiment 1

- lens: US10175493B1/embodiment-1
- source: US10175493B1
- example: Tables 1A to 1D in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.49
- f_number: 2.87
- half_field_deg: 8.8
- wavelength_um: 0.94
- reading: AI

## Description

Lens that projects a dot pattern at 940 nm from a laser chip, with a grating plate and a polymer
layer of adjustable curvature in front of 5 lens elements. By Largan Precision Co., Ltd., from the
patent "Projection lens system, projection apparatus, sensing module and electronic device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm, as printed. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 750 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.26 | 1.451 / 67.8 | diffraction grating plate, element 1 |
| 3 | infinity | 0.02 | air |  |
| 4 | infinity | 0.34 | 1.616 / 23.3 | focus tunable layer, polymer, element 2 |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.206 | 0.45 | 1.641 / 19.5 | element 1, element 3, asphere |
| 7 | 5.143 | 0.055 | air | asphere |
| 8 | 2.563 | 0.3 | 1.641 / 19.5 | element 2, element 4, asphere |
| 9 | 0.877 | 0.05 | air | asphere |
| 10 | 0.729 | 0.75 | 1.535 / 56 | element 3, element 5, asphere |
| 11 | 1.032 | 0.392 | air | asphere |
| 12 | -0.655 | 0.341 | 1.618 / 22.5 | element 4, element 6, asphere |
| 13 | -0.761 | 0.083 | air | asphere |
| 14 | -0.929 | 0.73 | 1.618 / 22.5 | element 5, element 7, asphere |
| 15 | -0.847 | 0.199 | air | to the image, asphere |

Materials are index at 940 nm / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.028342 | -1.0088E-02 | -7.968E-03 | 9.9676E-03 | 0 |
| 7 | -11.217 | -1.9506E-02 | 1.1006E-02 | -5.0397E-02 | 0 |
| 8 | -0.10935 | 9.846E-03 | -5.4974E-02 | -1.2344E-01 | 0 |
| 9 | 0.34977 | -2.985E-03 | -5.889E-02 | -6.1677E-02 | 0 |
| 10 | -0.17596 | -4.8239E-02 | 9.1873E-02 | 7.1319E-02 | 8.9878E-01 |
| 11 | -2.3361 | -7.0939E-03 | -1.0771E+00 | -4.9712E+00 | 0 |
| 12 | 0.4414 | -6.1346E-01 | 3.8544E+00 | -4.2897E+01 | 0 |
| 13 | -1.2875 | 1.9097E+00 | 4.5155E+00 | 3.2107E+00 | -5.7945E+01 |
| 14 | -8.0823 | 9.9959E-01 | 3.7737E+00 | -1.2239E+01 | 5.306E+00 |
| 15 | 0.25066 | 1.9403E-01 | -4.8913E-03 | 2.109E-01 | 1.1654E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 3.49 | mm | 0.014 | printed | Tables 1A to 1D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.199 | mm | 0.01 | printed | Tables 1A to 1D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mode 1 (20 degrees Celsius): surface 5 is plane. In mode 2 (50 degrees) its radius is -300 mm and
  makes good the change of the plastic lenses with temperature.
- The plate behind the stop carries a grating that multiplies the dots. It is entered as a plane
  plate.
- In table 1B some rows have fewer numbers than columns: A10 belongs to surface 10; A10 belongs to
  surfaces 13, 14, 15. Every other choice makes the picture at least three times less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
